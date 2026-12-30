// MAP24 "Left Hanging" (tools/map_lefthanging.py; PLAN.md, "MAP24 "Left Hanging": the first version, as decided"
// and "... the first playable version"): the level's own script, and its checks (LeftHangingTest, below). Three
// times: THEN is NOW + (0, 8192), BEFORE NOW + (0, 16384). The old door rule is on (then.zs, a door left hanging).
// Frames (NOW / THEN / BEFORE): A the test room 101 / 121 / 141 (BEFORE free in yard A), B the lobby 105 / 125,
// C the hall's bay 102 / 122 / 142, D the strongroom 104 / 124 / 144, E the wet bay 103 / 123 / 143. GREEN's far
// side 203 / 223 / 243 (the sump, the store, the cellar). Causes: 11 the test room's mouth (follows 141), 12 the
// hoist (BEFORE), 13 the valve (THEN), 14 the alcove entered (NOW), 15 the belt (THEN), 16 the heap (NOW), 17 the
// string line (BEFORE), 18 the company (THEN: he has stood THEN; the hall's first company comes on it). Basins NOW: 2410 the cistern, 2411 the sump, 2412..2415 the outfalls
// before 101, 105, 102, 104, 2417 the outfall before BLUE's far side 202 in the night room.
// The way out, built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago"): the night room NOW (way_home,
// one clean room since 2026-12-05) has BLUE's far side 202 in its west end, behind a pane of glass since 2026-12-11,
// and the brass frame 106 (plain, any door, since 2026-12-11; BLUE's alone until then) in its east end; 126 THEN in the sealed store (BLUE's far side 222 there), 146 BEFORE a brass pier in yard A (BLUE's far side
// 242 the trial pit). BLUE hung in 146: old BLUE in 126 and 106, the room open onto itself (ajar.zs, ComeHome).
//
// One history (PLAN.md, "MAP24 and the story: one history", 2026-12-23; STORY.md, points 1 to 3): THEN the Institute has
// always studied doors, and what it knows hangs THEN and NOW from the first tic whatever the player has done: the
// painting THE FIRST DOOR (pier A's), the frames' letters, the lobby's plan with its frames, record C, bay C's card, the
// maker's plate, the pattern plate beside frame A. (From 2026-12-04 until then there were two histories, and the first,
// in which nobody had found a door, was the start.) What a door the player hangs BEFORE itself leaves follows that door:
//  - in 141 (frame A; the cause 11): the card over 121 and 101, record A, the plate THE FIRST DOOR, the watchers, pier A's
//    tag, the brass pier 146 and its trim; and of play the plug before the brass door and the last fight NOW;
//  - in 142, 143 or 144: that pier's tag BEFORE and the card beside its frame THEN and NOW.
// Such a part says which door in its UDMF field user_hby<part> (decor args[3]): a mask of BEFORE's frames, bit k for
// 141 + k; none, frame A's. ShowMarks sets each to its texture with the door or without, at once both ways.
//
// Found only once he has been away (PLAN.md, "MAP24: found only once he has been away; the painting shows the pier",
// 2026-12-05): BEFORE is the player's present when he hangs a door there, and nobody has found it yet. So the parts
// that stand BEFORE (by their place: the side's line, the sector, the decor's spot at AjarThen.T_BEFORE: pier A's,
// C's, D's, E's tag, pier A's watchers, the brass pier 146 and its trim) follow `found`, not `held`: a door hung
// BEFORE is in `found` only once the console player has stood at another time (THEN or NOW) while it hung, and out
// of it at once when it is taken down. THEN and NOW (the door's future) follow `held` at once both ways, as before;
// the cause 11 and all of play follow the frames themselves, untouched.
//
// AjarLeftHanging: what is said. The first time he stands THEN or NOW with a colour door left BEFORE in 141: "A door was
// found here. / You left it hanging."; then the first time he stands in room A NOW with it there (the cause 11): "Fifty
// years on it hangs / where you found it." Each once; nothing at the start, nothing for another pier, nothing when the
// door is taken down again. The string line moved by hand BEFORE:
// "You move the builders' string / to the other row of pegs." (each move). The way out built by BLUE's old self in
// 106: "Fifty years on, the BLUE door hangs in the brass frame. ..."; undone again: "The brass frame is empty again.
// ..."

class AjarLeftHanging : EventHandler
{
	const MOUTH = 11;
	const ALCOVE = 14;                     // the second version: a cause NOW, set when the alcove is first entered
	const ALCOVE_X1 = 944; const ALCOVE_X2 = 1024; const ALCOVE_Y1 = 960; const ALCOVE_Y2 = 1024;     // NOW's box
	// the hall's first company THEN (task map24-company, 2026-12-20; STORY.md, "Monsters THEN, the rule"): a cause THEN
	// set the first tic he stands THEN (he starts NOW; THEN is first reached by a door that joins the times), so that
	// the nine of map_lefthanging's "hall then" come about a second later where they stood (cause 63). Never set back
	const COMPANY = 18;
	bool saidFound, saidHangs, built;
	// what the dressing follows (2026-12-05): bit k while a colour door (GREEN or BLUE, an old one too) hangs in frame
	// 141 + k (BEFORE's frames), found each tic; a part's mask holds while any of its frames has one. THEN's and NOW's
	// parts follow held; BEFORE's follow found (held, but a bit comes on only once the console player has stood at
	// another time than BEFORE while that door hung; off at once with held). Saved with the game, as every field here
	const FRAME_A = 1;                     // 141: the cause 11's own (a part with no mask)
	int held;
	int found;
	void FindHeld()
	{
		held = 0;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		for (int k = 0; k < 6; k++)
		{
			AjarFrame f = h.FindFrame(141 + k);
			AjarDoor d = f ? f.door : null;
			if (d && (AjarHandler.Placed(d) || d.IsOld())) held |= 1 << k;
		}
	}
	int Holds(int mask) { return (held & (mask ? mask : FRAME_A)) ? 1 : 0; }
	// what a part wants: its mask against found if it stands BEFORE, against held otherwise
	int Wants(int mask, bool before) { return ((before ? found : held) & (mask ? mask : FRAME_A)) ? 1 : 0; }
	// held, then found from it: what is no longer held is no longer found; what is held is found once the player is
	// at another time than BEFORE
	void FindFound(AjarThenHandler th, Actor p)
	{
		FindHeld();
		found &= held;
		if (p && th.when.TimeOf(p.pos.xy) != AjarThen.T_BEFORE) found |= held;
	}
	const TEST_X1 = 128; const TEST_X2 = 512; const TEST_Y1 = 528; const TEST_Y2 = 912;     // room A (NOW)
	// the second version: the string line BEFORE (cause 17: 0 at A, 1 at B), its strings on yard A's ground (the
	// strung one shows the string's flat, the other the ground's). The lodger NOW, bay C's 102 its home, keeps its own
	// law (enemies.zs, AjarLodger.TimesLaw)
	const LINE_CAUSE = 17;
	const STRING_A = 2405; const STRING_B = 2406;
	TextureID ground, cord;
	int strung;
	// the belt THEN (cause 15; its sectors tagged 924: the belt, the grate before 123 and 123's recess), 2026-12-01:
	// no crate ever stays in the way. One that has gone through a door hung in 123 is taken away once it is past the
	// far portal (out of the pump bay THEN: MAP17's hopper's way); with 123 empty one that reaches the belt's end
	// drops through the grate and is taken away there; one at rest over the grate or in the recess goes too. While
	// it runs a crate comes onto its start every FEED tics, never more than CRATES_MAX in the bay. While a player
	// stands on its sectors it does not carry (a pause of the scrolling: the cause's setting and the heap stay)
	const BELT_RUN = 15; const BELT_SECS = 924; const OFF = 8192;
	const BAY_X1 = 1664; const BAY_X2 = 1920; const BAY_Y1 = 384; const BAY_Y2 = 800;   // the pump bay THEN (NOW's y)
	const GRATE_Y = 724;                   // past the belt's end (720): over the grate
	const FEED = 100; const CRATES_MAX = 3; const FEED_X = 1792; const FEED_Y = 560;
	Array<int> beltSecs;
	bool beltHeld;
	int fed, feedClock, cratesTaken;

	static bool Here() { return level.mapname ~== "MAP24"; }

	void Say(string s)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info said at t=%d: %s", level.maptime, s);
	}

	override void WorldTick()
	{
		if (!Here()) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		let c = th.FindCause(MOUTH);
		if (!c) return;
		let p = players[consoleplayer].mo;
		let fc = AjarThenFrameCause(c);
		int now = fc ? fc.Want() : c.setting;  // the cause 11: a door hangs BEFORE in 141
		FindFound(th, p);
		if ((found & FRAME_A) && !saidFound) { saidFound = true; Say("A door was found here.\nYou left it hanging."); }
		if (now == 1 && saidFound && !saidHangs && p && th.when.TimeOf(p.pos.xy) == AjarThen.T_NOW
			&& p.pos.x > TEST_X1 && p.pos.x < TEST_X2 && p.pos.y > TEST_Y1 && p.pos.y < TEST_Y2)
		{
			saidHangs = true;
			Say("Fifty years on it hangs\nwhere you found it.");
		}
		ShowMarks();
		ShowGate();
		TendCamera(th, p);
		// the alcove (the third secret) first entered: its cause set, so the cacodemon's ambush comes (cause 63)
		let al = th.FindCause(ALCOVE);
		if (p && al && al.setting == 0 && p.pos.x > ALCOVE_X1 && p.pos.x < ALCOVE_X2 && p.pos.y > ALCOVE_Y1 && p.pos.y < ALCOVE_Y2)
			th.SetCause(al, 1, p);
		// he stands THEN for the first time: the company's cause set, so the hall's first company comes (cause 63)
		let co = th.FindCause(COMPANY);
		if (p && co && co.setting == 0 && th.when.TimeOf(p.pos.xy) == AjarThen.T_THEN)
			th.SetCause(co, 1, p);
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		TendBelt(th, h, p);
		ShowStrings(th);
		if (h && h.wayOutBuilt != built)
		{
			built = h.wayOutBuilt;
			Say(built ? "Fifty years on, the BLUE door hangs in the brass frame.\nThe night room has opened onto itself."
				: "The brass frame is empty again.\nThe BLUE door was never left hanging.");
		}
	}

	// --- the camera at pier D BEFORE (PLAN.md, "The photograph at the lodge"; hanging.zs) ----------------------------
	// Its shutter goes once in a game of the level: CLICK_DELAY tics after held first gains pier D's bit (a colour door
	// hung in 144) with the console player BEFORE; a door taken down and hung again, or a hang in another pier, does
	// nothing. The photograph it takes (AjarLodgePhoto) hangs in the lobby THEN and NOW from the first tic, whatever he
	// does: one history, the picture was always taken. Saved with the game (as found is): camSeen, camPrimed, clickAt,
	// clicked.
	const CAMERA_BIT = 8;                  // 144: pier D (BY["D"], map_lefthanging.py)
	const CLICK_DELAY = 17;                // half a second: the door's own sound is over
	bool camSeen, camPrimed, clicked;
	int clickAt, clickedAt;
	AjarCamera24 camera;
	AjarCameraFlash flash;
	bool camLooked;
	void TendCamera(AjarThenHandler th, Actor p)
	{
		if (!camLooked)
		{
			camLooked = true;
			let it = ThinkerIterator.Create("AjarCamera24");
			camera = AjarCamera24(it.Next());
		}
		bool hasD = (held & CAMERA_BIT) != 0;
		if (camPrimed && hasD && !camSeen && !clicked && !clickAt && p && th.when.TimeOf(p.pos.xy) == AjarThen.T_BEFORE)
			clickAt = level.maptime + CLICK_DELAY;
		camSeen = hasD;
		camPrimed = true;                  // (a door in 144 at the first tic was not hung there: no click)
		if (clickAt && level.maptime >= clickAt)
		{
			clickAt = 0;
			clicked = true;
			clickedAt = level.maptime;
			if (camera) flash = camera.Flash();
		}
	}

	// --- the belt THEN: its crates taken away, fed, and the belt held under the player ------------------------------
	bool InBay(Actor a)
	{
		let th = AjarThenHandler.Get();
		double y = a.pos.y - OFF;
		return th.when.TimeOf(a.pos.xy) == AjarThen.T_THEN && a.pos.x > BAY_X1 && a.pos.x < BAY_X2 && y > BAY_Y1 && y < BAY_Y2;
	}
	bool OnBelt(Actor a)
	{
		if (!a) return false;
		if (beltSecs.Size() == 0)
		{
			let it = level.CreateSectorTagIterator(BELT_SECS);
			int i;
			while ((i = it.Next()) >= 0) beltSecs.Push(i);
		}
		double r = a.radius;
		for (int k = 0; k < 5; k++)
		{
			Vector2 q = a.pos.xy + (k == 0 ? (0, 0) : ((k & 1) ? r : -r, (k & 2) ? r : -r));
			if (beltSecs.Find(level.PointInSector(q).Index()) < beltSecs.Size()) return true;
		}
		return false;
	}
	bool PlayerOnBelt()
	{
		for (int i = 0; i < MAXPLAYERS; i++) if (playeringame[i] && players[i].mo && OnBelt(players[i].mo)) return true;
		return false;
	}
	void TakeCrate(AjarCrate c, string why)
	{
		Actor.Spawn("ItemFog", c.pos, ALLOW_REPLACE);
		c.A_StartSound("misc/spawn", CHAN_AUTO, CHANF_DEFAULT, 0.6);
		cratesTaken++;
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info crate taken away (%s) at (%.1f,%.1f) t=%d", why, c.pos.x, c.pos.y - OFF * AjarThenHandler.Get().when.TimeOf(c.pos.xy), level.maptime);
		c.Destroy();
	}
	void TendBelt(AjarThenHandler th, AjarHandler h, Actor p)
	{
		let run = th.FindCause(BELT_RUN);
		if (!run) return;
		bool running = run.setting == 1;
		// held under the player: the scrolling paused while one stands on the belt's sectors (then.zs runs it again
		// on a change of the cause: held, it is stopped again every tic)
		bool hold = running && PlayerOnBelt();
		if (hold || beltHeld != hold)
		{
			if (hold || running) for (int i = 0; i < th.belts.Size(); i++) if (th.belts[i] && th.belts[i].args[0] == BELT_RUN) th.belts[i].Run(!hold);
			beltHeld = hold;
		}
		// the crates: none stays in the way
		AjarFrame f = h ? h.FindFrame(123) : null;
		bool empty = !f || !f.door;
		Array<AjarCrate> gone;
		Array<string> why;
		int inBay = 0;
		let it = ThinkerIterator.Create("AjarCrate");
		AjarCrate c;
		while (c = AjarCrate(it.Next()))
		{
			if (!InBay(c)) { gone.Push(c); why.Push("past the far portal"); continue; }
			if (c.pos.y - OFF > GRATE_Y && (empty || c.vel.xy.Length() < 0.05)) { gone.Push(c); why.Push(empty ? "through the grate" : "at rest before the portal"); continue; }
			inBay++;
		}
		for (int i = 0; i < gone.Size(); i++) TakeCrate(gone[i], why[i]);
		// fed while it carries
		if (!running || hold) return;
		if (++feedClock < FEED || inBay >= CRATES_MAX) return;
		Vector2 at = (FEED_X, OFF + FEED_Y);
		let n = AjarCrate(Actor.Spawn("AjarCrate", (at, level.PointInSector(at).floorplane.ZatPoint(at)), ALLOW_REPLACE));
		if (!n) return;
		if (!n.TestMobjLocation()) { n.Destroy(); return; }         // something stands on the belt's start: next tic
		n.angle = 90;
		fed++;
		feedClock = 0;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info crate fed onto the belt t=%d (%d in the bay)", level.maptime, inBay + 1);
	}

	// What follows a door hung BEFORE (tools/map_lefthanging.py, tools/look24.py): a side's part with the UDMF user fields
	// user_h1<part> and user_h2<part> (top, mid, bot) shows the first without its door and the second with it; a
	// sector's floor and ceiling the same (user_h1floor, user_h2floor, user_h1ceil, user_h2ceil); a piece of decor
	// (AjarHangingDecor) with args[2] 1 is there with its door only. Found once; each tic a part shows the other
	// texture of its two it is set (from the first tic, after a load, at once both ways). A part that shows neither
	// (something else has set it) is left alone. Which door a part follows (2026-12-05): its mask (user_hby<part>,
	// user_hbyfloor, user_hbyceil; decor args[3]) of BEFORE's frames, the second while a colour door hangs in any of
	// them; none, frame A's (the cause 11). A part that stands BEFORE (its line's middle, the sector's centre, the
	// decor's spot) follows found, the others held (Wants).
	Array<int> markSide, markPart, markSideBy;      // sides: the side, its part (Side.top, mid, bottom), its mask
	Array<string> markSide1, markSide2;
	Array<bool> markSideBefore;                     // ... it stands BEFORE
	Array<int> markSec, markPlane, markSecBy;       // sectors: the sector, its plane (Sector.floor, ceiling), its mask
	Array<string> markSec1, markSec2;
	Array<bool> markSecBefore;
	Array<AjarHangingDecor> markDecor;
	Array<bool> markDecorBefore;
	bool markLooked;
	int markSkipped;                       // (the tests) fields on a part that showed neither texture at the first tic
	static const string PARTS[] = { "top", "mid", "bot" };
	static bool Before(Vector2 p) { let th = AjarThenHandler.Get(); return th && th.when.TimeOf(p) == AjarThen.T_BEFORE; }
	void LookForMarks()
	{
		markLooked = true;
		for (int i = 0; i < level.sides.Size(); i++)
		{
			Side sd = level.sides[i];
			for (int k = 0; k < 3; k++)
			{
				string a = sd.GetUDMFString("user_h1" .. PARTS[k]), b = sd.GetUDMFString("user_h2" .. PARTS[k]);
				if (a == "" || b == "") continue;
				int part = k == 0 ? Side.top : k == 1 ? Side.mid : Side.bottom;
				string n = TexMan.GetName(sd.GetTexture(part));
				if (!(n ~== a) && !(n ~== b)) { markSkipped++; continue; }        // (a part the fields do not speak of: the other side's)
				markSide.Push(i); markPart.Push(part);
				markSide1.Push(a); markSide2.Push(b);
				int by = sd.GetUDMFInt("user_hby" .. PARTS[k]);
				markSideBy.Push(by ? by : FRAME_A);
				markSideBefore.Push(Before((sd.linedef.v1.p + sd.linedef.v2.p) / 2));
			}
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector sc = level.sectors[i];
			for (int k = 0; k < 2; k++)
			{
				string w = k ? "ceil" : "floor";
				string a = sc.GetUDMFString("user_h1" .. w), b = sc.GetUDMFString("user_h2" .. w);
				if (a == "" || b == "") continue;
				string n = TexMan.GetName(sc.GetTexture(k ? Sector.ceiling : Sector.floor));
				if (!(n ~== a) && !(n ~== b)) { markSkipped++; continue; }
				markSec.Push(i); markPlane.Push(k ? Sector.ceiling : Sector.floor);
				markSec1.Push(a); markSec2.Push(b);
				int by = sc.GetUDMFInt("user_hby" .. w);
				markSecBy.Push(by ? by : FRAME_A);
				markSecBefore.Push(Before(sc.centerspot));
			}
		}
		let it = ThinkerIterator.Create("AjarHangingDecor");
		AjarHangingDecor d;
		while (d = AjarHangingDecor(it.Next())) if (d.args[2] == 1) { markDecor.Push(d); markDecorBefore.Push(Before(d.pos.xy)); }
	}
	// (the tests) what the parts show: 0 every one its texture without its door, 1 every one the other, -1 mixed, -2 no
	// such part. Of the parts whose mask is `by` (0: frame A's).
	// `at` (2026-12-05): ANY every such part, LATER only THEN's and NOW's (they follow held), EARLY only BEFORE's (they
	// follow found)
	const ANY = -1; const LATER = 0; const EARLY = 1;
	int DecorBy(AjarHangingDecor d) { return d.args[3] ? d.args[3] : FRAME_A; }
	bool Counted(int mask, int by) { return mask == (by ? by : FRAME_A); }
	bool CountedAt(int mask, bool before, int by, int at) { return Counted(mask, by) && (at == ANY || (at == EARLY) == before); }
	int ShownParts(int by = -1, int at = ANY)
	{
		if (!markLooked) LookForMarks();
		if (by < 0 && at == ANY) return markSide.Size() + markSec.Size() + markDecor.Size();
		int n = 0;
		for (int k = 0; k < markSide.Size(); k++) if (by < 0 ? (at == EARLY) == markSideBefore[k] : CountedAt(markSideBy[k], markSideBefore[k], by, at)) n++;
		for (int k = 0; k < markSec.Size(); k++) if (by < 0 ? (at == EARLY) == markSecBefore[k] : CountedAt(markSecBy[k], markSecBefore[k], by, at)) n++;
		for (int k = 0; k < markDecor.Size(); k++) if (markDecor[k] && (by < 0 ? (at == EARLY) == markDecorBefore[k] : CountedAt(DecorBy(markDecor[k]), markDecorBefore[k], by, at))) n++;
		return n;
	}
	int Shown(int by = 0, int at = ANY)
	{
		if (!markLooked) LookForMarks();
		int n0 = 0, n1 = 0;
		for (int k = 0; k < markSide.Size(); k++)
		{
			if (!CountedAt(markSideBy[k], markSideBefore[k], by, at)) continue;
			if (!level.sides[markSide[k]].GetTexture(markPart[k]).IsValid()) continue;     // (146's face with a door in it: nothing shown)
			string n = TexMan.GetName(level.sides[markSide[k]].GetTexture(markPart[k]));
			if (n ~== markSide1[k]) n0++; else if (n ~== markSide2[k]) n1++; else return -1;
		}
		for (int k = 0; k < markSec.Size(); k++)
		{
			if (!CountedAt(markSecBy[k], markSecBefore[k], by, at)) continue;
			string n = TexMan.GetName(level.sectors[markSec[k]].GetTexture(markPlane[k]));
			if (n ~== markSec1[k]) n0++; else if (n ~== markSec2[k]) n1++; else return -1;
		}
		for (int k = 0; k < markDecor.Size(); k++)
		{
			let d = markDecor[k];
			if (!d || !CountedAt(DecorBy(d), markDecorBefore[k], by, at)) continue;
			if (!d.bInvisible) n1++; else n0++;
		}
		if (n0 + n1 == 0) return -2;
		return n1 == 0 ? 0 : n0 == 0 ? 1 : -1;
	}
	// (the tests) every part shows what its own rule wants this tic: its frames against found BEFORE, against held
	// THEN and NOW (as last found by WorldTick)
	bool Consistent()
	{
		if (!markLooked) LookForMarks();
		for (int k = 0; k < markSide.Size(); k++)
			if (level.sides[markSide[k]].GetTexture(markPart[k]).IsValid()     // (146's face with a door in it: nothing shown)
				&& !(TexMan.GetName(level.sides[markSide[k]].GetTexture(markPart[k])) ~== (Wants(markSideBy[k], markSideBefore[k]) ? markSide2[k] : markSide1[k]))) return false;
		for (int k = 0; k < markSec.Size(); k++)
			if (!(TexMan.GetName(level.sectors[markSec[k]].GetTexture(markPlane[k])) ~== (Wants(markSecBy[k], markSecBefore[k]) ? markSec2[k] : markSec1[k]))) return false;
		for (int k = 0; k < markDecor.Size(); k++)
		{
			let d = markDecor[k];
			if (d && d.bInvisible != !Wants(DecorBy(d), markDecorBefore[k])) return false;
		}
		return true;
	}
	// (the tests) this side's part follows a door
	bool Tends(int side, int part)
	{
		if (!markLooked) LookForMarks();
		for (int k = 0; k < markSide.Size(); k++) if (markSide[k] == side && markPart[k] == part) return true;
		return false;
	}
	void ShowMarks()
	{
		if (!markLooked) LookForMarks();
		for (int k = 0; k < markSide.Size(); k++)
		{
			Side sd = level.sides[markSide[k]];
			int h = Wants(markSideBy[k], markSideBefore[k]);
			string want = h ? markSide2[k] : markSide1[k], other = h ? markSide1[k] : markSide2[k];
			string n = TexMan.GetName(sd.GetTexture(markPart[k]));
			if (n ~== want || !(n ~== other)) continue;
			sd.SetTexture(markPart[k], TexMan.CheckForTexture(want, TexMan.Type_Any));
		}
		for (int k = 0; k < markSec.Size(); k++)
		{
			Sector sc = level.sectors[markSec[k]];
			int h = Wants(markSecBy[k], markSecBefore[k]);
			string want = h ? markSec2[k] : markSec1[k], other = h ? markSec1[k] : markSec2[k];
			string n = TexMan.GetName(sc.GetTexture(markPlane[k]));
			if (n ~== want || !(n ~== other)) continue;
			sc.SetTexture(markPlane[k], TexMan.CheckForTexture(want, TexMan.Type_Any));
		}
		for (int k = 0; k < markDecor.Size(); k++)
		{
			let d = markDecor[k];
			if (!d) continue;
			bool hide = !Wants(DecorBy(d), markDecorBefore[k]);
			if (d.bInvisible != hide) d.bInvisible = hide;
		}
	}

	// BEFORE: the plot's gate (its line GATE_LINE, locked with keys 1 and 2, Line_SetBlocking clears its blocking):
	// shown open (AJLHGO) once it no longer blocks
	const GATE_LINE = 2491;
	bool gateShown;
	void ShowGate()
	{
		if (gateShown) return;
		let it = level.CreateLineIdIterator(GATE_LINE);
		int i = it.Next();
		if (i < 0) { gateShown = true; return; }
		Line l = level.lines[i];
		if (l.flags & Line.ML_BLOCKING) return;
		let open = TexMan.CheckForTexture("AJLHGO", TexMan.Type_Any);
		for (int k = 0; k < 2; k++) if (l.sidedef[k]) l.sidedef[k].SetTexture(Side.mid, open);
		gateShown = true;
	}

	// BEFORE: the string line's two strings on the ground, the strung one shown (the line's cause: moved by hand, USE
	// on a string or a peg, since 2026-12-05); each move after the first tic is said
	void ShowStrings(AjarThenHandler th)
	{
		let c = th.FindCause(LINE_CAUSE);
		if (!c) return;
		if (!cord.IsValid())
		{
			cord = TexMan.CheckForTexture("AJLHSTR", TexMan.Type_Any);
			let it = level.CreateSectorTagIterator(STRING_A);
			int i = it.Next();
			if (i < 0) return;
			ground = level.sectors[i].GetTexture(Sector.floor);
			strung = -1;
		}
		if (c.setting == strung) return;
		if (strung >= 0) Say("You move the builders' string\nto the other row of pegs.");
		strung = c.setting;
		for (int k = 0; k < 2; k++)
		{
			let it = level.CreateSectorTagIterator(k ? STRING_B : STRING_A);
			int i;
			while ((i = it.Next()) >= 0) level.sectors[i].SetTexture(Sector.floor, k == strung ? cord : ground);
		}
	}
}

// The checks: MAP=MAP24 MODE=n tools/smoke.sh.
//   1 the way through (tools/puzzle24.py's shortest, 13 door actions since 2026-12-04: GREEN from 101, the plot's
//     gate, GREEN in 141 and the lines), to the way out: door actions by USE, the
//     frames walked through, the landing and the stair walked, the swim to the ledge; the Institute's own dressing from
//     the first tic and to the end (2026-12-23); GREEN in 144: pier D's card, its tag once he is THEN, room A as it was,
//     nothing said; GREEN in 141: the lines, once he is THEN; BLUE from the vestibule carried back to yard A and hung in 146; the night room walked into
//     through the hatch, out by old BLUE in 106; ordinary company removed (the ambushes are seen to come: ajar.zs
//     takes each away as it comes)
//   2 the level's rules, posed: the start (GREEN in 101, nothing of a door in 141, the Institute's dressing there); the
//     ten-year door refused at 121 and 141, the clocked door in 101 (its leaf in 121); frame A's parts both ways at once,
//     each line once;
//     rusted; the plug following 141 (waiting for the player); BLUE in 141 counting; the brass door without a key;
//     the plot's gate (keys 1 and 2, both sides); the swaps at 122 and 123; the old door's refusals; the sump filling through old GREEN in 103 and
//     draining through old GREEN in the lobby's outfall room; key 2 not reachable dry; the hoist and the levers;
//     the megasphere by the ten-year door in 144; the way out built: the hatch from the vestibule (2026-12-05: it
//     stops BLUE both ways, lets empty hands through both ways), the pane over BLUE's far side (2026-12-11: walked and
//     run at through BLUE in 105, nobody passes; the frame seen; a shot stopped), 106 taking any door (GREEN: no way
//     out, BLUE swapped in: the way out; the clocked door, its leaf in 126), 126 and 146 taking BLUE only, BLUE in 146
//     (old BLUE in 126 and 106, the mouths an exit) and taken down again (the room shut), old BLUE in 103 (the
//     cistern runs out into the night room's grate); a door in another pier (2026-12-05): GREEN in 144, 143, 142 turns
//     that pier's own, BLUE in 146 nothing, never room A's, and the Institute's dressing never changes (2026-12-23);
//     found only once he has been away (2026-12-05): a door hung and taken without leaving BEFORE says nothing; pier
//     D's and pier A's own BEFORE not at once, there after a tic at another time, gone at once when taken
//   3 views (tools/smoke_MAP24_3.cfg: a shot at 70 n; the start first, then with GREEN in 141; pier D right after hanging and
//     after having been away, 2026-12-05; the builders' board BEFORE, 2026-12-23)
//   5 the tour of the look board (tools/look24.py; tools/board24_shots.sh, whose header numbers the shots)
//   11 BEFORE's frames are builders' doorways, the pattern plate, the maker's plate (2026-12-20; PLAN.md, the section
//     of that name): the empty faces by time (141..144 AJRAWFR, 121 AJFRAME, 146 AJRAWFR, and
//     AJFRAME with a door in 141), 141 raw again once GREEN is taken down; the trial pit's far side 242 boarded up until BLUE hangs
//     BEFORE and again once it is taken down (2026-12-22); and the views
//     (tools/smoke_MAP24_11.cfg: a shot at 70 n; for GLES EXTRA="+vid_preferbackend 2")
//   12 the hall's first company THEN comes once he stands THEN (task map24-company, 2026-12-20): none of the nine in
//     the hall THEN at the start and while he is NOW; the cause 18 set on his first tic THEN (through the clocked door
//     in 105), the nine at their spots about a second later, the level's monster total as before; NOW and THEN again,
//     GREEN in 141, a save and a load, NOW and THEN again: nothing more comes (tools/smoke_MAP24_12.cfg: two
//     shots of the hall THEN from the lobby, before they come and after, a save and a load)
//   13 what the fitters did BEFORE, over a save and a load (task map24-found-save-load, 2026-12-30; two saves, two loads,
//     tools/smoke_MAP24_13.cfg): GREEN hung in 141 and BLUE in 144 by USE; saved before he has been away, loaded after he
//     has: pier A's and pier D's own not there, every picture of the level as at the save, then he goes away and it comes,
//     said once; saved again BEFORE with it there, the doors taken down, loaded: there from the first tic, every picture as
//     at the save, nothing said again however he goes, the camera's one click still one; both doors taken: gone at once
//   62 the fought walk (foughtwalk.zs; PLAN.md, "The fought walk: MAP24's walk", 2026-12-25): the way of mode 1 with the
//     monsters in and no god mode, every set-down of it a leg on foot; mode 1's checks run with it
//     (tools/fought.sh MAP24 62 <out>)
class LeftHangingTest : EventHandler
{
	const OFF = 8192;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const SIDERUNKEY = 0x2800;     // strafing at a run (sidemove, right)
	const MOUTH = 11; const HOIST = 12; const VALVE = 13;
	const CISTERN = 2410; const SUMP = 2411; const OUT_E = 2416;     // OUT_E: the pump bay THEN, an outfall
	const OUT_N = 2417;            // the night room's grate before BLUE's far side 202 (NOW), an outfall
	const HOME_MOUTH = 590;        // the night room's two mouths (ajarmap.way_home)
	const BOTTOM = -128;
	// the hoist (map_lefthanging.py; since 2026-11-28 the landing rises in steps): the stair's top, the deck down and
	// up, the gallery
	const STAIRTOP_Z = 80; const DECK_DOWN = 16; const DECK_UP = 104; const GALLERY_Z = 128;
	int tic, cur, tt;
	int checks, fails, cleared;
	AjarHandler h;
	AjarThenHandler th;
	AjarDoor clocked, shadow, ten, tenShadow, green, blue;
	// --- bones as steps (kennel.zs, AjarKennel; on here since "The two laws in MAP21, MAP22 and MAP24"): a HellKnight
	// killed THEN by script, and its bones NOW a step, solid
	Actor bigOne;
	AjarKennelStep StepAt(Vector2 p)
	{
		let it = ThinkerIterator.Create("AjarKennelStep");
		AjarKennelStep s;
		while (s = AjarKennelStep(it.Next())) if ((s.pos.xy - p).Length() < 2) return s;
		return null;
	}
	string StepInfo(AjarKennelStep s)
	{
		if (!s) return "no step";
		string who = s.bones && s.bones.who ? "" .. s.bones.who.GetClassName() : "nothing";
		return String.Format("step at (%.0f,%.0f,%.0f), radius %.0f, height %.0f, solid %d, the bones of a %s", s.pos.x, s.pos.y, s.pos.z, s.radius, s.height, s.bSolid, who);
	}
	bool IsKnightsStep(AjarKennelStep s) { return s && s.bSolid && abs(s.height - 24) < 0.01 && abs(s.radius - 24) < 0.01 && s.bones && s.bones.who == bigOne; }
	// a HellKnight THEN at x, y + OFF (x, y NOW's), killed at once
	void KillThen(double x, double y)
	{
		Vector2 p = (x, y + OFF);
		bigOne = Actor.Spawn("HellKnight", (p, level.PointInSector(p).floorplane.ZatPoint(p)));
		if (bigOne) bigOne.DamageMobj(null, null, bigOne.health + 1000, 'None');
	}
	// its body THEN and its bones NOW gone again (the step goes with its bones)
	void ClearBones()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse c;
		while (c = AjarThenCorpse(it.Next())) if (c.who == bigOne) gone.Push(c);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		if (bigOne) { bigOne.ClearCounters(); bigOne.Destroy(); }
	}

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP24"; }

	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0, double z = -1e9)
	{
		if (fought) { Foot(x, y); TurnTo(ang); return; }
		mo.SetOrigin((x, y, z > -1e8 ? z : FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	static const string timeNames[] = { "NOW", "THEN", "BEFORE" };
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y - TimeOf(mo) * OFF, mo.pos.z, mo.angle, timeNames[TimeOf(mo)]); }
	bool Facing(Actor mo, double ang) { return abs(Actor.DeltaAngle(fought ? cameFacing : mo.angle, ang)) < 1; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	AjarBasin Basin(int tag) { return th.wh ? th.wh.BasinOfTag(tag) : null; }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }
	string Carried() { return h.carried ? h.carried.Label() : "-"; }
	bool Open(int id) { Line l = h.FindLine(id); return l && !(l.flags & Line.ML_BLOCKING); }
	bool Has(Actor mo, int k) { return mo.FindInventory(String.Format("AjarKey%d", k)) != null; }
	bool InBox(Actor a, int t, double x1, double y1, double x2, double y2)
	{
		double y = a.pos.y - t * OFF;
		return TimeOf(a) == t && a.pos.x > x1 && a.pos.x < x2 && y > y1 && y < y2;
	}
	bool InSump(Actor a) { return InBox(a, 0, 1024, 448, 1600, 1024); }
	bool InStrong(Actor a, int t) { return InBox(a, t, 1536, -512, 2048, -16); }
	bool InHallOrLobby(Actor a, int t) { return InBox(a, t, 0, 0, 2048, 512); }
	// a door in 141 (2026-12-04): the cause 11 (1 with it), as it wants to be; what frame A's parts show
	// (AjarLeftHanging.Shown: 1 with the door, 0 without, -1 mixed); the plug before the brass door (NOW, ceiling 0
	// shut, 112 open)
	int Wants() { let fc = AjarThenFrameCause(Cause(MOUTH)); return fc ? fc.Want() : -1; }
	bool Shows(int hh) { return LH().Shown() == hh; }
	// (2026-12-05) the parts that follow a mask of BEFORE's frames: frame A's (1), a pier C, E or D
	// of its own (2, 4, 8); none of a pier's own in a build with no look (AJAR_LOOK24=0: no letters, no cards)
	const BY_A = 1; const BY_C = 2; const BY_E = 4; const BY_D = 8;
	// (2026-12-05, PLAN.md "MAP24: found only once he has been away; the painting shows the pier") which parts: ANY every
	// one, LATER THEN's and NOW's (they follow what hangs BEFORE at once), EARLY BEFORE's (they follow `found`: on only
	// once the player has been at another time while the door hung)
	const ANY = -1; const LATER = 0; const EARLY = 1;
	bool ShowsBy(int by, int hh, int at = ANY) { int n = LH().Shown(by, at); return n == hh || (n == -2 && by != BY_A && NoPainting()); }
	bool ShowsLater(int hh) { return LH().Shown(0, LATER) == hh; }
	bool ShowsEarly(int hh) { return LH().Shown(0, EARLY) == hh; }
	string ByInfo()
	{
		let lh = LH();
		return String.Format("held %d found %d; frame A's %d (%d parts; BEFORE's %d of %d), C %d (%d; BEFORE's %d), D %d (%d; BEFORE's %d), E %d (%d; BEFORE's %d); each as its rule wants %d; cause 11 %d; the plug %.0f; said found %d; said: %s",
			lh.held, lh.found, lh.Shown(BY_A), lh.ShownParts(BY_A), lh.Shown(BY_A, EARLY), lh.ShownParts(BY_A, EARLY),
			lh.Shown(BY_C), lh.ShownParts(BY_C), lh.Shown(BY_C, EARLY), lh.Shown(BY_D), lh.ShownParts(BY_D), lh.Shown(BY_D, EARLY),
			lh.Shown(BY_E), lh.ShownParts(BY_E), lh.Shown(BY_E, EARLY), lh.Consistent(), Cause(MOUTH).setting, CZ(464, 920), lh.saidFound, h.said);
	}
	string MarksSaid()
	{
		let lh = LH();
		return String.Format("cause 11: %d (wants %d), frame A's parts show %d (%d parts in all, %d fields passed by; THEN's and NOW's %d, BEFORE's %d of %d; held %d found %d); the plug's ceiling %.0f; said found %d fifty %d; said: %s",
			Cause(MOUTH).setting, Wants(), lh.Shown(), lh.ShownParts(), lh.markSkipped, lh.Shown(0, LATER), lh.Shown(0, EARLY), lh.ShownParts(-1, EARLY), lh.held, lh.found,
			CZ(464, 920), lh.saidFound, lh.saidHangs, h.said);
	}
	string MouthInfo() { return MarksSaid() .. String.Format("; room A's mouth NOW %.0f THEN %.0f", CZ(320, 520), CZ(320, OFF + 520)); }
	// the plot's gate BEFORE (its line at y 528, x 256..384)
	const GATE_LINE = 2491;
	string GateTex() { return PartAt(256, 2 * OFF + 528, 384, 2 * OFF + 528, Side.mid).MakeUpper(); }
	bool GateIs(string n) { return GateTex() == n; }
	string GateSaid() { return String.Format("gate %s, %s; said: %s", Open(GATE_LINE) ? "open" : "blocking", GateTex(), h.said); }
	string Water()
	{
		let c = Basin(CISTERN), s = Basin(SUMP);
		return String.Format("cistern %.2f, sump %.2f (valve %d)", c ? c.w : -999, s ? s.w : -999, Cause(VALVE).setting);
	}
	string DoorsSaid()
	{
		string s = "";
		for (int i = 0; i < 6; i++)
		{
			AjarDoor d = i == 0 ? clocked : i == 1 ? shadow : i == 2 ? ten : i == 3 ? tenShadow : i == 4 ? green : blue;
			s = s .. String.Format("%s%s in %d; ", d.Label(), d.IsShadow() ? "(shadow)" : "", d.frame ? d.frame.args[0] : 0);
		}
		return s .. "carried " .. Carried() .. "; " .. Olds() .. "; said: " .. h.said;
	}
	// the old door in frame id: GREEN's, so many years old, open onto its far side `far` at that time
	bool OldOf(int id, int years, int far) { return OldOfDoor(green, id, years, far); }
	bool OldOfDoor(AjarDoor of, int id, int years, int far)
	{
		AjarFrame f = F(id);
		AjarDoor o = f ? f.door : null;
		if (!o || !o.IsOld() || o.oldOf != of || o.oldYears != years || o.args[0] != far || !Open(far) || !Open(id)) return false;
		string spr = String.Format("%s%d", years > 10 ? "AJQ" : "AJO", of.Colour());
		return o.sprite == Actor.GetSpriteIndex(spr) && !o.bInvisible;
	}
	// the night room's mouths: both an exit to walk into (ComeHome), or as built (the frame's mouth the frame's use
	// line, the far side's plain)
	bool MouthsExit()
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; if (l.special != 243 || !(l.activation & SPAC_Cross)) return false; n++; }
		return n == 2;
	}
	bool MouthsShut()
	{
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i, n = 0;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			bool frame = l.v1.p.x > 600;
			if (frame ? l.special != 130 || l.args[0] != 106 || !(l.activation & SPAC_Use) : l.special != 0) return false;
			n++;
		}
		return n == 2;
	}
	string Mouths()
	{
		string s = "mouths:";
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0) { Line l = level.lines[i]; s = s .. String.Format(" x %.0f special %d args[0] %d activation %d;", l.v1.p.x, l.special, l.args[0], l.activation); }
		return s .. String.Format(" wayOutBuilt %d", h.wayOutBuilt);
	}
	bool BlueLeans() { return !blue.frame && !blue.carried && !blue.bInvisible && (blue.pos.xy - blue.SpawnPoint.xy).Length() < 1; }
	// behind the brass door (2026-12-05): the vestibule (BLUE leans there) and, through the hatch in its north side,
	// the night room, one room (until then a grille parted it into a west half and an east one)
	// (the vestibule an L: the column 432..496 before the door, east of it 496..576 down to y 928 (912 east of 512))
	bool InVest(Actor a) { return InBox(a, 0, 432, 912, 576, 976) && !InBox(a, 0, 432, 912, 496, 944); }
	bool InNight(Actor a) { return InBox(a, 0, 368, 992, 688, 1248); }
	// BLUE's far side's recess NOW behind the pane (2026-12-11): x 352..368, the pane at 368
	bool InRecess(Actor a) { return InBox(a, 0, 300, 1072, 368, 1168); }
	double paneMax, panePuffX;
	Actor paneZombie;
	int paneZombie0;
	string panePuff;
	void TrackPane(Actor mo) { if (TimeOf(mo) == 0 && mo.pos.x > 200 && mo.pos.x < 700 && abs(mo.pos.y - 1120) < 128) paneMax = max(paneMax, mo.pos.x); }
	string PaneSaid() { return String.Format("; the furthest east behind the pane 368 %+.1f", paneMax - 368); }
	int OldCount()
	{
		int n = 0;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld()) n++;
		return n;
	}
	string Olds()
	{
		string s = "old:";
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
			if (d.IsOld()) s = s .. String.Format(" %s in %d (%d years, onto %d)", d.Label(), d.frame ? d.frame.args[0] : 0, d.oldYears, d.args[0]);
		return s;
	}
	// ambushers still to come, of cause g (63: and args[4] arg)
	int ToCome(int g, int arg = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == g && (arg < 0 || a.args[4] == arg)) n++;
		return n;
	}
	// the notice over 121: the plain level's (gfx_lefthanging), or a look's (tools/look24.py hangs it first: its
	// first picture THEN, AJ4<look>P00T)
	bool IsNotice(string n) { n = n.MakeUpper(); return n == "AJLHN0" || (n.Left(3) == "AJ4" && n.Mid(4) == "P00T"); }
	// ... and without the door in 141 the bare wall in its place (AJLHB0, or a look's twin AJ4<look>Q00T)
	bool IsNoNotice(string n) { n = n.MakeUpper(); return n == "AJLHB0" || (n.Left(3) == "AJ4" && n.Mid(4) == "Q00T"); }
	bool NoticeShows(int hh) { string n = UpperAt(288, OFF + 912, 352, OFF + 912); return hh ? IsNotice(n) : IsNoNotice(n); }
	// the upper texture of the line a-b (either side)
	string UpperAt(double x1, double y1, double x2, double y2) { return PartAt(x1, y1, x2, y2, Side.top); }
	string PartAt(double x1, double y1, double x2, double y2, int part)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			bool here = (l.v1.p == (x1, y1) && l.v2.p == (x2, y2)) || (l.v1.p == (x2, y2) && l.v2.p == (x1, y1));
			if (!here) continue;
			for (int k = 0; k < 2; k++)
			{
				if (!l.sidedef[k]) continue;
				string n = TexMan.GetName(l.sidedef[k].GetTexture(part));
				if (n != "" && n != "-") return n;
			}
		}
		return "-";
	}
	// The Institute's own dressing (2026-12-23, PLAN.md "MAP24: one history, as built"): every picture THEN and NOW that
	// follows no door, as it was at the first tic (FixLook), the painting THE FIRST DOOR among them, the green door on
	// pier A (AJ4<look>PFG<time>, the lobby's west wall (0, 352)-(0, 480)). A build with no painting (AJAR_LOOK24=0)
	// passes with a note.
	bool NoPainting()
	{
		for (int lk = 1; lk <= 4; lk++) for (int t = 0; t < 2; t++)
			if (TexMan.CheckForTexture(String.Format("AJ4%dPFG%s", lk, t ? "T" : "N"), TexMan.Type_Any).IsValid()) return false;
		return true;
	}
	bool IsPicture(string n) { n = n.MakeUpper(); return n.Length() == 8 && n.Left(3) == "AJ4" && n.Mid(4, 1) == "P"; }
	string PaintingAt(int t) { return PartAt(0, 352 + t * OFF, 0, 480 + t * OFF, Side.mid).MakeUpper(); }
	Array<int> fixSide, fixPart;
	Array<string> fixTex;
	void FixLook()
	{
		if (fixSide.Size()) return;
		for (int i = 0; i < level.sides.Size(); i++) for (int part = 0; part < 3; part++)
		{
			let l = level.sides[i].linedef;
			if (th.when.TimeOf((l.v1.p + l.v2.p) / 2) == AjarThen.T_BEFORE) continue;
			string n = TexMan.GetName(level.sides[i].GetTexture(part));
			if (!IsPicture(n) || LH().Tends(i, part)) continue;
			fixSide.Push(i); fixPart.Push(part); fixTex.Push(n);
		}
	}
	bool Institute()
	{
		if (NoPainting()) return true;
		for (int t = 0; t < 2; t++) { string n = PaintingAt(t); if (!IsPicture(n) || n.Mid(4) != (t ? "PFGT" : "PFGN")) return false; }
		for (int k = 0; k < fixSide.Size(); k++) if (!(TexMan.GetName(level.sides[fixSide[k]].GetTexture(fixPart[k])) ~== fixTex[k])) return false;
		return fixSide.Size() > 0;
	}
	string InstituteSaid() { return NoPainting() ? "no painting in this build" : String.Format("the painting NOW %s, THEN %s; %d pictures that follow no door", PaintingAt(0), PaintingAt(1), fixSide.Size()); }
	// ... and that they are there at all: the letters over B, C, D and E, the plan, record C (THEN and NOW), bay C's card
	// with the maker's plate THEN and the plate NOW: each a picture that follows no door
	// (from, to, 0 over a mouth or 1 the wall, the times: 1 NOW, 2 THEN)
	static const int FIXED[] = { 0, 224, 0, 288, 0, 3,  800, 576, 864, 576, 0, 3,  1760, -512, 1824, -512, 0, 3,
		1760, 768, 1824, 768, 0, 3,  64, 512, 192, 512, 1, 3,  712, 576, 792, 576, 1, 3,  876, 576, 948, 576, 1, 1,  880, 576, 944, 576, 1, 2 };
	string missing;
	bool InstituteHung()
	{
		missing = "";
		if (NoPainting()) return true;
		for (int k = 0; k < FIXED.Size(); k += 6) for (int t = 0; t < 2; t++)
		{
			if (!(FIXED[k + 5] & (1 << t))) continue;
			int part = FIXED[k + 4] ? Side.mid : Side.top;
			string n = PartAt(FIXED[k], FIXED[k + 1] + t * OFF, FIXED[k + 2], FIXED[k + 3] + t * OFF, part);
			if (!IsPicture(n) || fixTex.Find(n) == fixTex.Size()) missing = missing .. String.Format(" (%d,%d) %s %s;", FIXED[k], FIXED[k + 1], timeNames[t], n);
		}
		return missing == "";
	}

	// --- the player's controls, as beforetest.zs ------------------------------------------------------------------
	int fwd, strafe;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; strafe = s; }
	void WalkTo(double x, double y) { if (fought) { Foot(x, y); return; } walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn || strafe)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = strafe;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// 60 in front of a frame's mouth, facing it: walk 24 tics through it
	void Through(Actor mo, double x, double y, double ang) { if (fought) { Push(x, y, ang); return; } Pose(mo, x, y, ang); Keys(WALKKEY); }
	void Use(Actor mo, double x, double y, double ang) { if (fought) { Press(x, y, ang); return; } h.said = ""; Pose(mo, x, y, ang); PressUse(mo); }

	// --- MODE=62, the fought walk (foughtwalk.zs): the way of mode 1 with the monsters in and no god mode. Mode 1's Way runs
	// as it is, but what sets him down there (Pose, Use, Through) and WalkTo are here errands on foot (Foot, TurnTo, Press,
	// Push), done one after the other; until they are done, and while the hand holds the walk, Way's clock (tic) stands.
	// So a crossing ends when he is across, not after 24 tics, and mode 1's checks are made as in mode 1.
	bool fought;
	enum EErrand { E_FOOT, E_FACE, E_PRESS, E_PUSH, E_BRASS }
	Array<int> errand;
	Array<double> errX, errY, errAng;
	void AddErrand(int kind, double x, double y, double ang) { errand.Push(kind); errX.Push(x); errY.Push(y); errAng.Push(ang); }
	void Foot(double x, double y) { AddErrand(E_FOOT, x, y, 0); }
	void TurnTo(double ang) { AddErrand(E_FACE, 0, 0, ang); }
	void Press(double x, double y, double ang) { Foot(x, y); AddErrand(E_PRESS, x, y, ang); }
	void Push(double x, double y, double ang) { Foot(x, y); AddErrand(E_PUSH, x, y, ang); }
	Vector2 wasAt;
	double wasAng, cameFacing;         // which way the last door he went through turned him out (the hand may turn him at once)
	bool FoughtHolds(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		// (a door turns him by the angle between its sides: what he faced as he went in, and that turn)
		if (tic && (mo.pos.xy - wasAt).Length() > 120) cameFacing = (errand.Size() && errand[0] == E_PUSH ? errAng[0] : wasAng) + Actor.DeltaAngle(wasAng, mo.angle);
		fw.area = FoughtArea(mo);
		return tic && fw.Holds(mo, String.Format("tic %d, %s", tic, fw.area));
	}

	// the rooms by time, a tree whose root is the hall with the lobby (THEN and NOW) or the yard (BEFORE): each room's way out,
	// point by point, into the next one towards the root. A leg to another room goes by them
	enum ERoom { R_HALL, R_ROOM_A, R_BAY_C, R_BAY_E, R_LANDING, R_PIT, R_LEDGE, R_HOIST_TOP, R_GALLERY, R_VEST, R_NIGHT, R_STRONG, R_SOUTH, R_YARD, R_PLOT, R_BEHIND_142 }
	int RoomAt(double x, double y)
	{
		int t = int(floor((y + 1024) / OFF));
		y -= t * OFF;
		if (t == 2) return x > 1024 ? R_YARD : x > 128 && x < 512 && y > 528 && y < 912 ? R_PLOT : y > 600 ? R_BEHIND_142 : R_YARD;
		if (x > 1536 && y < -8) return R_STRONG;
		if (y < -8) return R_SOUTH;
		if (x > 2048) return x > 2304 && y > 384 ? R_GALLERY : y > 384 || (x > 2080 && x < 2176 && y > 224) ? R_HOIST_TOP : R_HALL;
		if (x < 700 || x < 800 && y > 912) return t == 0 && y > 912 && x > 360 ? (y > 984 ? R_NIGHT : R_VEST) : y > 512 ? R_ROOM_A : R_HALL;
		if (y <= 384) return R_HALL;
		if (x < 970 && y < 700) return R_BAY_C;
		if (x > 1620) return R_BAY_E;
		return y < 448 || (x < 1088 && y < 690) ? R_LANDING : x > 1440 && y > 864 ? R_LEDGE : R_PIT;
	}
	static int RoomOut(int room, Array<double> px, Array<double> py)
	{
		static const int WAYS[] = {     // room, the next one, its points (0, 0: none); bay E's: beside the belt, whose crates stand in the middle
			R_ROOM_A, R_HALL, 320, 560, 320, 300, 0, 0,          R_BAY_C, R_HALL, 832, 440, 832, 300, 0, 0,
			R_BAY_E, R_HALL, 1712, 700, 1712, 430, 1712, 300,         R_LANDING, R_HALL, 1056, 420, 1056, 330, 0, 0,
			R_PIT, R_LANDING, 1056, 760, 1056, 420, 0, 0,        R_LEDGE, R_PIT, 1400, 944, 0, 0, 0, 0,
			R_HOIST_TOP, R_HALL, 2112, 440, 2112, 180, 1980, 180, R_GALLERY, R_HOIST_TOP, 2400, 448, 2112, 448, 0, 0,
			R_VEST, R_ROOM_A, 464, 960, 464, 870, 0, 0,          R_NIGHT, R_VEST, 464, 1040, 464, 960, 0, 0,
			R_SOUTH, R_HALL, 768, -60, 768, 60, 0, 0,            R_PLOT, R_YARD, 320, 560, 320, 470, 0, 0,
			R_BEHIND_142, R_YARD, 640, 700, 700, 500, 0, 0 };
		for (int k = 0; k < WAYS.Size(); k += 8) if (WAYS[k] == room)
		{
			for (int i = k + 2; i < k + 8; i += 2) if (WAYS[i] || WAYS[i + 1]) { px.Push(WAYS[i]); py.Push(WAYS[i + 1]); }
			return WAYS[k + 1];
		}
		return -1;
	}
	Array<double> legX, legY;          // the leg's points still to come, the next one last
	void FindLeg(Actor mo, double x, double y)
	{
		legX.Clear(); legY.Clear();
		double dy = TimeOf(mo) * OFF;
		Array<int> up, down;
		for (int r = RoomAt(mo.pos.x, mo.pos.y); r >= 0; ) { up.Push(r); Array<double> a, b; r = RoomOut(r, a, b); }
		for (int r = RoomAt(x, y); r >= 0; ) { down.Push(r); Array<double> a, b; r = RoomOut(r, a, b); }
		// (the last thing to do first: the goal; the ways into its rooms; the ways out of his, the last one first)
		legX.Push(x); legY.Push(y);
		for (int i = 0; i < down.Size() && up.Find(down[i]) == up.Size(); i++)
		{
			Array<double> px, py;
			RoomOut(down[i], px, py);
			for (int k = 0; k < px.Size(); k++) { legX.Push(px[k]); legY.Push(py[k] + dy); }
		}
		int n = 0;
		while (n < up.Size() && down.Find(up[n]) == down.Size()) n++;
		for (int i = n - 1; i >= 0; i--)
		{
			Array<double> px, py;
			RoomOut(up[i], px, py);
			for (int k = px.Size() - 1; k >= 0; k--) { legX.Push(px[k]); legY.Push(py[k] + dy); }
		}
	}

	int errAt, bestAt, again, refound, across, turns, ledFor, pressedAt, footTic;
	double best;
	Vector2 bestTo;
	void NextErrand()
	{
		errand.Delete(0); errX.Delete(0); errY.Delete(0); errAng.Delete(0);
		legX.Clear(); legY.Clear();
		errAt = 0;
	}
	void Steer(PlayerPawn mo, double ang, int f)
	{
		mo.angle = ang;
		mo.player.cmd.forwardmove = f;
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
	}
	// a tic on foot toward (x, y); true: there, and at rest if it is where he stops. As map22.zs's Drive and Go
	bool Toward(PlayerPawn mo, double x, double y, bool rest)
	{
		Vector2 d = (x, y) - mo.pos.xy;
		double l = d.Length();
		if ((bestTo - (x, y)).Length() > 1 || footTic != level.maptime - 1 && l > best + 32) { bestTo = (x, y); best = 1e9; bestAt = 0; ledFor = 0; }
		footTic = level.maptime;
		if (l < best - 4) { best = l; bestAt = 0; }
		else bestAt++;
		if (l < 8 && (!rest || mo.vel.xy.Length() < 1.5) || !rest && l < 24) return true;
		// a door that shut again while he fought: USE at it, as a player would
		if (bestAt > 20 && again < 8 && DoorAgain(mo)) { again++; bestAt = 0; pressedAt = level.maptime; }
		if (ledFor < 700 && (!again || level.maptime - pressedAt > 70) && AjarFoughtWalk.Get().Round(mo, (x, y))) { ledFor++; bestAt = 0; return false; }
		double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
		Steer(mo, l > 2 ? VectorAngle(d.x, d.y) : mo.angle, rest && l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY);
		return false;
	}
	bool DoorAgain(Actor mo)
	{
		FLineTraceData t;
		mo.LineTrace(mo.angle, 64, 0, TRF_THRUACTORS, 28, data: t);
		if (t.HitType != TRACE_HitWall || !t.HitLine || (t.HitLine.special != 12 && t.HitLine.special != 13)) return false;
		PressUse(mo);
		Info(String.Format("tic %d: the door ahead is shut: USE, %s", tic, Where(mo)));
		return true;
	}
	// a tic of the errands; false: none left, Way's clock goes on
	bool Feet(PlayerPawn mo)
	{
		if (!errand.Size()) return false;
		double x = errX[0], y = errY[0], ang = errAng[0];
		bool first = !errAt++;
		if (first) { again = refound = across = turns = pushFor = 0; pushing = false; bestTo = (1e6, 1e6); }
		switch (errand[0])
		{
		case E_FOOT:
			if (first) FindLeg(mo, x, y);
			int n = legX.Size() - 1;
			if (Toward(mo, legX[n], legY[n], n == 0)) { legX.Pop(); legY.Pop(); if (n == 0) NextErrand(); return true; }
			if (bestAt <= 105) return true;
			// no nearer for three seconds: the way looked for anew from where he is, twice; then given up (Way's own checks say
			// what that comes to: mode 1 too walks him at the hatch that stops BLUE)
			if (refound++ < 2) { FindLeg(mo, x, y); bestTo = (1e6, 1e6); return true; }
			Info(String.Format("tic %d: the leg to (%.0f,%.0f) given up toward (%.0f,%.0f), %s", tic, x, y - TimeOf(mo) * OFF, legX[n], legY[n] - TimeOf(mo) * OFF, Where(mo)));
			NextErrand();
			return true;
		case E_FACE:
			mo.angle = ang; mo.pitch = 0;
			NextErrand();
			return false;
		case E_BRASS:
			if (CZ(464, 936) >= 100) { NextErrand(); return true; }        // (else as E_PRESS)
		case E_PRESS:
			// (a fight between the leg and the press may have left him a little aside)
			if ((mo.pos.xy - (x, y)).Length() > 12 && errAt < 350) { Toward(mo, x, y, true); return true; }
			h.said = "";
			mo.angle = ang; mo.pitch = 0;
			PressUse(mo);
			NextErrand();
			return true;           // (Way looks at it a tic later, as in mode 1)
		case E_PUSH:
			Vector2 d = mo.pos.xy - (x, y);
			if (d.Length() > 300)          // through: on for a few tics, clear of the door
			{
				if (!across++) crossAng = cameFacing;
				Steer(mo, crossAng, across < 10 ? WALKKEY : 0);
				if (across >= 16) { mo.angle = crossAng; NextErrand(); }
				return true;
			}
			if (across) { Info(String.Format("tic %d: slid back through the door: again, %s", tic, Where(mo))); across = 0; pushing = false; }
			// before the door's line first (a fight, or what stood in the doorway), then through
			double off = abs(d.x * sin(ang) - d.y * cos(ang));
			if (!pushing || off > 12)
			{
				if (pushing) Info(String.Format("tic %d: %.0f beside the door's line: back, %s", tic, off, Where(mo)));
				pushing = false;
				if (!Toward(mo, x, y, true) && bestAt < 105) return true;
				pushing = true; pushFor = 0;
			}
			Steer(mo, ang, WALKKEY);
			if (++pushFor < 70) return true;
			pushing = false;
			bestTo = (1e6, 1e6);
			Info(String.Format("tic %d: not through the door in 70 tics, against %s: back and again, %s", tic, mo.BlockingMobj ? "" .. mo.BlockingMobj.GetClassName() : mo.BlockingLine ? "a wall" : "nothing", Where(mo)));
			if (++turns >= 8) NextErrand();
			return true;
		}
		return false;
	}
	// BLUE from the column before the brass door: due east along y 960 he stops at x 472 against the hatch's jamb, out of
	// BLUE's reach; so a step south of that, over the open leaf's sill (the door opened from inside first if it has shut)
	void ToBlue()
	{
		Brass(464, 960, 270);
		Press(482, 950, 0);
	}
	// the brass door, USE from (x, y) only while it is not open (USE would shut it)
	void Brass(double x, double y, double ang) { Foot(x, y); AddErrand(E_BRASS, x, y, ang); }
	bool pushing;
	int pushFor;
	double crossAng;
	// the part of the level he is in, by time, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		static const string NAMES[] = { "the hall", "room A", "bay C", "bay E, the pumps", "the sump and its landing", "the sump and its landing", "the ledge (key 2)", "the hoist's stair and gallery",
			"the hoist's stair and gallery", "the vestibule and the night room", "the vestibule and the night room", "the strongroom (key 1)", "the south room", "the site", "the site", "the site" };
		int r = RoomAt(mo.pos.x, mo.pos.y);
		return timeNames[TimeOf(mo)] .. ", " .. (r == R_HALL && mo.pos.x < 640 ? "the lobby" : r == R_HALL && mo.pos.x > 2048 ? "the hoist bay" : NAMES[r]);
	}
	// by script: a door out of its frame into the hands, or into a frame (its other leaf with it)
	void ScriptUnhang(AjarDoor d) { if (d.frame) h.carried = h.Unhang(d.frame); }
	void ScriptHang(AjarDoor d, int id)
	{
		ScriptUnhang(d);
		if (h.carried == d) h.carried = null;
		h.Hang(d, F(id));
	}
	void PutBack(AjarDoor d)
	{
		if (d.frame) ScriptUnhang(d);
		d.carried = false;
		d.SetOrigin(d.SpawnPoint, false);
		d.Show();
		if (h.carried == d) h.carried = null;
	}
	void InHand(AjarDoor d)
	{
		if (h.carried && h.carried != d) PutBack(h.carried);
		if (d.frame) ScriptUnhang(d);
		d.carried = true;
		d.Hide();
		h.carried = d;
	}
	void Set(int tid, int s) { let c = Cause(tid); th.SetCause(c, s, null); th.Snap(c); }
	Array<Actor> kept;          // MODE=6: a monster a check puts in on purpose (a stand-in under the player); MODE=12: the company
	void ClearOrdinary()
	{
		Array<Actor> l;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int md = CVar.GetCVar("ajar_autotest").GetInt();
		bool keepLodger = md == 6 || md == 7;                               // (MODE=6 watches it, 7 shows it)
		while (a = Actor(it.Next())) if (a.bIsMonster && !(a is "PlayerPawn") && a.health > 0 && !(keepLodger && a is "AjarLodger") && kept.Find(a) == kept.Size()) l.Push(a);
		for (int i = 0; i < l.Size(); i++) { l[i].ClearCounters(); l[i].Destroy(); cleared++; }
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		if (AjarFoughtWalk.On())
		{
			fought = true;
			if (FoughtHolds(PlayerPawn(mo)) || Feet(PlayerPawn(mo))) { wasAt = mo.pos.xy; wasAng = mo.angle; return; }     // (the walk's clock waits)
		}
		tic++;
		FixLook();
		int mode = fought ? 1 : CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == AjarDoor.CLOCKED) { if (d.IsShadow()) shadow = d; else clocked = d; }
				else if (d.args[1] == AjarDoor.TENYEAR) { if (d.IsShadow()) tenShadow = d; else ten = d; }
				else if (d.args[1] == 3) green = d;
				else if (d.args[1] == 2) blue = d;
			}
			if (!fought) mo.player.cheats |= CF_GODMODE;
			if (mode != 3 && !fought) mo.player.cheats |= CF_NOTARGET;
			total0 = level.total_monsters;          // (MODE=12: before any clearing)
			if (mode == 12 || fought) h.keepAmbushers = true;
			Info(String.Format("times %d, old doors %d; causes %d, cause sectors %d; clocked %d shadow %d ten-year %d shadow %d green %d; basins %d %d",
				th.when.Times(), th.when.OldDoors(), th.causes.Size(), th.secIdx.Size(),
				clocked != null, shadow != null, ten != null, tenShadow != null, green != null, Basin(CISTERN) != null, Basin(SUMP) != null));
			Info(String.Format("blue %d, the night room's outfall %d", blue != null, Basin(OUT_N) != null));
		}
		// (the views: the places, not their company; MODE=6: none of Doom's monsters at any tic, its checks are of the
		// level's rules, not of a fight: the lodger is its own, held at home until its checks)
		if (mode != 12 && !fought && (mode == 5 || mode == 6 || (mode != 3 && mode != 7 ? tic % 35 == 1 : tic == 1))) ClearOrdinary();
		cur = 2;
		if (mode == 1) Way(mo);
		else if (mode == 2) Rules(mo);
		else if (mode == 3) Views(mo);
		else if (mode == 5) { Tour(mo); return; }
		else if (mode == 6) Second(mo);
		else if (mode == 7) Views2(mo);
		else if (mode == 8) Camera(mo);
		else if (mode == 9) CameraViews(mo);
		else if (mode == 10) CameraSaved(mo);
		else if (mode == 11) RawViews(mo);
		else if (mode == 12) CompanyThen(mo);
		else if (mode == 13) FoundSaved(mo);
		Drive(mo);
		if (fought) { wasAt = mo.pos.xy; wasAng = mo.angle; }
	}
	void Done() { Console.Printf("AJARTEST leftHangingDone=1 checks=%d failed=%d", checks, fails); }
	// the lodger hurt or killed, by what (every mode: a lodger dead in a run says how)
	static string Who(Actor a) { return a ? String.Format("%s at (%.1f,%.1f,%.1f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z) : "nothing"; }
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !(e.Thing is "AjarLodger")) return;
		Console.Printf("AJARTEST info the lodger hurt at t=%d: %d (%s) by %s, through %s; health %d, at (%.1f,%.1f,%.1f); the player at (%.1f,%.1f,%.1f)",
			level.maptime, e.Damage, e.DamageType, Who(e.DamageSource), Who(e.Inflictor), e.Thing.health, e.Thing.pos.x, e.Thing.pos.y, e.Thing.pos.z,
			players[consoleplayer].mo.pos.x, players[consoleplayer].mo.pos.y, players[consoleplayer].mo.pos.z);
	}
	// MODE=12: every monster that comes THEN after the start, where it is the tic it came and when
	override void WorldThingSpawned(WorldEvent e)
	{
		if (Testing() && CVar.GetCVar("ajar_autotest").GetInt() == 13 && e.Thing && e.Thing.bIsMonster) monstersCame++;
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 12 || !th || !th.when || tic < 2) return;
		let a = e.Thing;
		if (!a || !a.bIsMonster || th.when.TimeOf(a.pos.xy) != AjarThen.T_THEN) return;
		Info(String.Format("came THEN: %s at (%.0f,%.0f), level time %d", a.GetClassName(), a.pos.x, a.pos.y - OFF, level.maptime));
		came.Push(a); cameX.Push(a.pos.x); cameY.Push(a.pos.y); cameAt.Push(level.maptime); cameCls.Push(a.GetClassName());
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || !(e.Thing is "AjarLodger")) return;
		Console.Printf("AJARTEST info the lodger killed at t=%d by %s, through %s, at (%.1f,%.1f,%.1f)", level.maptime, Who(e.Thing.target), Who(e.Inflictor), e.Thing.pos.x, e.Thing.pos.y, e.Thing.pos.z);
	}

	// === MODE=1: the way through =====================================================================================
	// tools/puzzle24.py's shortest (13 door actions, 2026-12-04), its door actions in its order; its two causes set at
	// no cost (the belt run THEN, the line at B) are left out: neither is on the way (the puzzle solves in 13 without
	// either)
	int fullAt, key1At, key2At;
	void Way(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		if (Seg(2) && tt == 1)
		{
			Check("threeTimesOldDoors", th.when.Times() == 3 && th.when.OldDoors() && TimeOf(mo) == AjarThen.T_NOW, Where(mo));
			Check("doorsAtTheStart", green.frame == F(101) && !green.IsOld() && !F(121).door && !F(141).door && ten.frame == F(122) && tenShadow.frame == F(142) && !clocked.frame && OldCount() == 0, DoorsSaid());
			Check("nothingOfADoorIn141AtTheStart", Cause(MOUTH).setting == 0 && Shows(0) && CZ(320, 520) == 128 && CZ(320, OFF + 520) == 128 && CZ(464, 920) == 0, MarksSaid());
			Check("instituteStudiesDoorsFromTheFirstTic", Institute() && InstituteHung(), InstituteSaid() .. missing);
			Check("dryAtTheStart", sump && cistern && !sump.Wet() && !cistern.Wet(), Water());
		}
		// 1, 2: the clocked door taken in the lobby and hung in 105; through into THEN
		if (At()) { if (fought) Use(mo, 100, 170, 270); else { Pose(mo, 100, 170, 270); clocked.Used(mo); } }
		if (At()) Check("tookTheClockedDoor", h.carried == clocked, DoorsSaid());
		if (At()) Use(mo, 42, 256, 180);
		if (At()) Check("clockedIn105", clocked.frame == F(105) && shadow.frame == F(125), DoorsSaid());
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyThen", InHallOrLobby(mo, 1) && Facing(mo, 0), Where(mo)); }
		if (At()) Check("noNoticeOverTheEmptyFrame121", NoticeShows(0) && !F(121).door, UpperAt(288, OFF + 912, 352, OFF + 912));
		// 3, 4: the ten-year door taken from its rig in 122 (empty hands) and hung in 123; through it into yard B
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At())
		{
			Check("tenYearFrom122", h.carried == ten && !F(122).door && !F(142).door, DoorsSaid());
			// MAP24's ten-year door is new THEN: not the second look MAP27's wears (user_aged; 2026-12-20)
			Check("tenYearNewNotAged", !ten.Aged() && !tenShadow.Aged() && ten.TenYearHand() == "AJDYA0" && ten.BackTex() == "AJDR11",
				String.Format("aged %d %d, hand %s, leaf %s", ten.Aged(), tenShadow.Aged(), ten.TenYearHand(), ten.BackTex()));
		}
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At())
		{
			Check("tenYearIn123", ten.frame == F(123) && tenShadow.frame == F(143) && !h.carried, DoorsSaid());
			Check("tenYearHungNewBothTimes", ten.sprite == Actor.GetSpriteIndex('AJDY') && tenShadow.sprite == Actor.GetSpriteIndex('AJDY'));
		}
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardB", InBox(mo, 2, 1600, -704, 2624, 1216) && abs(mo.pos.z) < 1, Where(mo)); }
		// the hoist's lever BEFORE
		if (At()) Use(mo, 2054, 2 * OFF + 448, 0);
		if (Seg(90) && tt == 89) Check("hoistUp", Cause(HOIST).setting == 1 && FZ(2240, 448) == DECK_UP && FZ(2240, OFF + 448) == DECK_UP && FZ(2240, 2 * OFF + 448) == DECK_UP,
			String.Format("%.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("backIntoThePumpBayThen", InBox(mo, 1, 1664, 384, 1920, 768) && abs(mo.pos.z + 120) < 1, Where(mo)); }
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyNow", InHallOrLobby(mo, 0), Where(mo)); Pose(mo, 320, 300, 90); WalkTo(320, 800); }
		// 5: GREEN taken from 101 NOW, room A's doorway: nothing changes, nothing is said
		if (Seg(90) && tt == 89) Check("intoRoomA", InBox(mo, 0, 128, 528, 512, 912) && Shows(0) && CZ(464, 920) == 0, Where(mo) .. "; " .. MarksSaid());
		if (At()) Use(mo, 320, 870, 90);
		if (At()) Check("tookGreenFrom101", h.carried == green && !F(101).door && OldCount() == 0 && Cause(MOUTH).setting == 0, DoorsSaid());
		if (Seg(10) && tt == 9) Check("nothingSaidTakingGreen", Shows(0) && !LH().saidFound && !Said("found"), MarksSaid());
		// through the clocked door and the ten-year door to yard B
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardBWithGreen", InBox(mo, 2, 1600, -704, 2624, 1216) && h.carried == green, Where(mo)); }
		// 6: GREEN in 144: old GREEN in 124 and 104
		if (At()) Use(mo, 1792, 2 * OFF - 470, 270);
		if (At()) Check("greenIn144", green.frame == F(144) && OldOf(124, 10, 223) && OldOf(104, 50, 203) && !h.carried && Cause(MOUTH).setting == 0, DoorsSaid());
		// (2026-12-05) a door left BEFORE in pier D: the card by 124 and 104 at once; room A as it was (frame A's parts
		// without a door, the plug the wall), the Institute's dressing as it was. BEFORE is his present: nobody has found
		// it yet, pier D has no tag ("MAP24: found only once he has been away; the painting shows the pier")
		if (Seg(3) && tt == 2)
		{
			Check("hungInPierDItsCardThenAndNowAtOnce", ShowsBy(BY_D, 1, LATER) && ShowsBy(BY_C, 0) && ShowsBy(BY_E, 0) && Institute(), ByInfo() .. "; " .. InstituteSaid());
			Check("hungInPierDNoTagYet", ShowsBy(BY_D, 0, EARLY) && !(LH().found & BY_D) && LH().Consistent(), ByInfo());
			Check("hungInPierDRoomAStaysOrdinary", ShowsBy(BY_A, 0) && NoticeShows(0) && Cause(MOUTH).setting == 0 && CZ(464, 920) == 0 && !F(101).door && !F(121).door, ByInfo());
		}
		// ... and once he has gone THEN (through the ten-year door in 143 / 123), the tag under D's letter; nothing said (only of 141)
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(24) && tt == 23)
		{
			Keys();
			Check("pierDTagOnceAwayNothingSaid", TimeOf(mo) == AjarThen.T_THEN && ShowsBy(BY_D, 1) && (LH().found & BY_D) && !LH().saidFound && !Said("found") && LH().Consistent(), ByInfo());
		}
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyNowAgain", InHallOrLobby(mo, 0), Where(mo)); }
		// NOW: down the sump's stair, through GREEN's far side and old GREEN in 104 into the strongroom: key 1
		if (At()) { Pose(mo, 1056, 420, 90); WalkTo(1056, 760); }
		if (Seg(70) && tt == 69) Check("downTheSumpsStair", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1, Where(mo));
		if (At()) Through(mo, 1184, 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheStrongroomNow", InStrong(mo, 0) && Facing(mo, 90), Where(mo)); WalkTo(1792, -300); }
		if (Seg(50) && tt == 49) { Check("key1", Has(mo, 1), Where(mo)); key1At = tic; }
		if (At()) Through(mo, 1792, -452, 270);
		if (Seg(24) && tt == 23) { Keys(); Check("backIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1 && Facing(mo, 270), Where(mo)); }
		// 7: back to yard B, GREEN taken from 144
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardBAgain", InBox(mo, 2, 1600, -704, 2624, 1216), Where(mo)); }
		if (At()) Use(mo, 1792, 2 * OFF - 470, 270);
		if (At()) Check("greenFrom144", h.carried == green && OldCount() == 0, DoorsSaid());
		if (Seg(3) && tt == 2) Check("takenFromPierDGoneAtOnceNothingSaid", Shows(0) && ShowsBy(BY_D, 0) && !LH().found && LH().Consistent() && !LH().saidFound && !Said("found") && Institute(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(24) && tt == 23) Keys();
		// THEN: across the landing to the gallery, the valve
		if (At()) { Pose(mo, 2112, OFF + 448, 0); WalkTo(2400, OFF + 448); }
		if (Seg(80) && tt == 79) Check("acrossTheLandingThen", InBox(mo, 1, 2304, 384, 2560, 704) && abs(mo.pos.z - 128) < 1, Where(mo));
		if (At()) Use(mo, 2530, OFF + 608, 0);
		if (At()) { Check("valveOpen", Cause(VALVE).setting == 1, Water()); fullAt = -1; }
		if (At()) Check("ambushAtKey1", ToCome(1) == 0, String.Format("%d to come, %d tics after key 1", ToCome(1), tic - key1At));
		// 8: GREEN swapped into 123 for the ten-year door: old GREEN NOW in 103, in the full cistern; the sump fills
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapGreenFor123", green.frame == F(123) && h.carried == ten && OldOf(103, 40, 203), DoorsSaid());
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyNowWithTheTenYearDoor", InHallOrLobby(mo, 0) && h.carried == ten, Where(mo)); Pose(mo, 1184, 420, 90); }
		if (Seg(1050))
		{
			if (fullAt < 0 && sump.w >= BOTTOM + 95.5) fullAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpFull", abs(cistern.w - (-120 + 96)) < 0.01 && abs(sump.w - (BOTTOM + 96)) < 0.6,
				String.Format("full in %d tics; %s", fullAt, Water()));
		}
		// the swim: from the water before the ledge, the walk and jump keys
		if (At()) Pose(mo, 1400, 944, 0, 0, sump.w - 40);
		if (Seg(105)) Keys(WALKKEY, BT_JUMP);
		if (At()) { Keys(); Check("swamOntoTheLedge", mo.pos.x > 1440 && abs(mo.pos.z - (BOTTOM + 112)) < 1, Where(mo)); WalkTo(1500, 950); }
		if (Seg(40) && tt == 39) { Check("key2", Has(mo, 2), Where(mo)); key2At = tic; }
		if (Seg(200) && tt == 199) Check("ambushAtKey2", ToCome(2) == 0, String.Format("%d to come", ToCome(2)));
		// 9, 10: the ten-year door back in 122, GREEN taken from 123: the sump keeps its water
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("tenYearBackIn122", ten.frame == F(122) && tenShadow.frame == F(142) && !h.carried, DoorsSaid());
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (Seg(70) && tt == 69) Check("greenFrom123TheSumpStaysFull", h.carried == green && OldCount() == 0 && abs(sump.w - (BOTTOM + 96)) < 0.6, DoorsSaid() .. "; " .. Water());
		// through the ten-year door to yard A; the plot's gate with keys 1 and 2; into the plot
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardA", InBox(mo, 2, -192, -384, 1024, 1216), Where(mo)); }
		if (At()) Check("gateShutAtFirst", !Open(GATE_LINE) && GateIs("AJLHGS"), GateSaid());
		if (At()) Use(mo, 320, 2 * OFF + 488, 90);
		if (Seg(5) && tt == 4) Check("gateOpensWithKeys1And2", Open(GATE_LINE) && GateIs("AJLHGO") && Has(mo, 1) && Has(mo, 2), GateSaid());
		if (At()) WalkTo(320, 2 * OFF + 840);
		if (Seg(90) && tt == 89) Check("intoThePlot", InBox(mo, 2, 128, 528, 512, 912), Where(mo));
		// 11: GREEN hung BEFORE in 141: the door found on the site, old GREEN in 121 and 101
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (At()) Check("greenIn141", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Cause(MOUTH).setting == 1, DoorsSaid());
		// (2026-12-05) THEN and NOW frame A's parts at once; BEFORE pier A, its watchers and the brass pier as they were
		// while he stays BEFORE, nothing said; once he is THEN, all of it, "A door was found here."
		if (Seg(3) && tt == 2)
		{
			Check("frameAThenAndNowAtOnce", ShowsLater(1) && ShowsBy(BY_D, 0) && Institute(), MarksSaid() .. "; " .. InstituteSaid());
			Check("pierANotFoundWhileHeIsThere", ShowsEarly(0) && !(LH().found & BY_A) && !LH().saidFound && !Said("found") && LH().Consistent(), MarksSaid());
		}
		if (At()) WalkTo(320, 2 * OFF + 400);
		if (Seg(90) && tt == 89) Check("outOfThePlotByTheGate", InBox(mo, 2, 128, 0, 512, 512) && ShowsEarly(0), Where(mo) .. "; " .. MarksSaid());
		if (At()) Through(mo, 832, 2 * OFF + 516, 90);
		if (Seg(24) && tt == 23)
		{
			Keys();
			Check("foundOnceAway", TimeOf(mo) == AjarThen.T_THEN && Shows(1) && ShowsEarly(1) && LH().saidFound && Said("A door was found here.") && Said("You left it hanging.") && ShowsBy(BY_D, 0) && LH().Consistent(), MarksSaid());
		}
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Pose(mo, 320, 300, 90); }
		if (Seg(250) && tt == 249)
		{
			Check("plugOpenBeforeTheBrassDoor", CZ(464, 920) == 112 && !LH().saidHangs, MarksSaid());
			Check("lastFightCame", ToCome(63, MOUTH * 16 + 1) == 0, String.Format("%d to come", ToCome(63, MOUTH * 16 + 1)));
			Check("sumpDrainsThroughOldGreenIn101", sump.w < BOTTOM + 90, Water());
		}
		// room A NOW, the test room: "Fifty years on it hangs / where you found it."; the brass door (no keys), the
		// vestibule with BLUE leaning, the night room through the hatch: not yet opened onto itself
		if (At()) WalkTo(320, 800);
		if (Seg(90) && tt == 89) Check("intoTheTestRoomFiftyYearsOn", InBox(mo, 0, 128, 528, 512, 912) && LH().saidHangs && Said("Fifty years on it hangs"), Where(mo) .. "; said: " .. h.said);
		if (At()) { if (fought) Brass(464, 880, 90); else Use(mo, 464, 880, 90); }
		if (Seg(40) && tt == 39) Check("brassDoorOpens", CZ(464, 936) > 64, String.Format("ceiling %.0f", CZ(464, 936)));
		if (At()) WalkTo(464, 1120);
		if (Seg(90) && tt == 89)
			Check("inTheNightRoomUnbuiltThroughTheHatch", InNight(mo) && BlueLeans() && !F(106).door && !h.wayOutBuilt && MouthsShut(), Where(mo) .. "; " .. Mouths());
		if (At()) WalkTo(464, 960);
		// (the vestibule is 32 deep: a walk's glide carries him on through the open brass door; out of the night room
		// southward is through the hatch)
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("backThroughTheHatchEmptyHanded", !InNight(mo) && mo.pos.y > 860 && !h.carried, Where(mo)); }
		// 12: BLUE picked up in the vestibule, by USE from the column before the door, turned east (where a player
		// stands coming in); the hatch does not let it through
		if (At()) { if (fought) ToBlue(); else Use(mo, 480, 960, 0); }
		if (At()) Check("tookBlue", h.carried == blue, DoorsSaid());
		if (At()) { Pose(mo, 464, 956, 90); WalkTo(464, 1120); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("theHatchStopsBlue", InVest(mo) && h.carried == blue, Where(mo)); }
		// back out through the brass door: into the vestibule, where the door shuts behind (150 octics, about 19
		// seconds), and opened from inside by USE with BLUE in hand (2026-11-28: Vadim was locked in here), room A, the
		// lobby
		// (MODE=62: left out, the door shutting behind him: on foot he stands a hair south of 960, in the leaf's way, and holds it open)
		if (At()) { Pose(mo, 464, 960, 270); if (fought) { tic += 701; Info("left out: the brass door shut behind him"); } }     // (put, not walked: a walk's glide carried him out through the door)
		if (Seg(700) && tt == 699) Check("brassDoorShutBehind", CZ(464, 936) == 0 && InVest(mo), String.Format("ceiling %.0f; %s", CZ(464, 936), Where(mo)));
		if (At()) { if (fought) Brass(464, 960, 270); else Use(mo, 464, 960, 270); }
		if (Seg(40) && tt == 39) Check("brassDoorOpensFromInside", CZ(464, 936) > 64 && h.carried == blue, String.Format("ceiling %.0f", CZ(464, 936)));
		if (At()) WalkTo(464, 860);
		if (Seg(70) && tt == 69) { Check("backInTheTestRoomWithBlue", InBox(mo, 0, 128, 528, 512, 912) && h.carried == blue, Where(mo)); WalkTo(320, 860); }
		if (Seg(40) && tt == 39) WalkTo(320, 300);
		if (Seg(90) && tt == 89) Check("outIntoTheLobbyWithBlue", InHallOrLobby(mo, 0) && h.carried == blue, Where(mo));
		// THEN through the clocked door in 105 (a handful comes into the hall, BLUE first come through), yard A
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheLobbyThenWithBlue", InHallOrLobby(mo, 1) && h.carried == blue, Where(mo)); WalkTo(760, OFF + 300); }
		if (Seg(120) && tt == 119) { walking = false; Keys(); }
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoYardAWithBlue", InBox(mo, 2, -192, -384, 1024, 1216) && h.carried == blue, Where(mo)); }
		// 13: BLUE hung BEFORE in the brass pier 146: old BLUE in 126 (ten years) and 106 (fifty), the room open
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("blueIn146", blue.frame == F(146) && !h.carried && OldOfDoor(blue, 126, 10, 222) && OldOfDoor(blue, 106, 50, 202) && h.wayOutBuilt && MouthsExit(),
			DoorsSaid() .. "; " .. Mouths());
		if (Seg(10) && tt == 9) Check("saidOpenedOntoItself", Said("The night room has opened onto itself."), h.said);
		if (At()) Through(mo, 832, 2 * OFF + 516, 90);
		if (Seg(24) && tt == 23) Keys();
		if (At()) Check("ambushAtBlue", ToCome(12) == 0, String.Format("%d to come", ToCome(12)));
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Pose(mo, 320, 300, 90); WalkTo(320, 800); }
		// room A, the brass door, the vestibule, the night room through the hatch with empty hands, out by old BLUE
		if (Seg(90) && tt == 89) Check("intoTheTestRoomAgain", InBox(mo, 0, 128, 528, 512, 912) && Shows(1), Where(mo) .. "; " .. MarksSaid());
		if (At()) { if (fought) Brass(464, 880, 90); else Use(mo, 464, 880, 90); }
		if (Seg(40) && tt == 39) WalkTo(464, 1040);
		if (Seg(70) && tt == 69) { Check("inTheNightRoomBuiltThroughTheVestibuleAndTheHatch", InNight(mo) && !h.carried && h.wayOutBuilt, Where(mo)); WalkTo(580, 1060); }
		if (Seg(50) && tt == 49)
		{
			Check("acrossTheCleanNightRoom", InNight(mo) && mo.pos.x > 540, Where(mo));
			Check("eachLineOnce", LH().saidFound && LH().saidHangs, MarksSaid());
			Check("instituteTheSameToTheEnd", Institute() && InstituteHung(), InstituteSaid() .. missing);
			Info(String.Format("ordinary company cleared %d; %s", cleared, Water()));
			Done();
			WalkTo(620, 1120);
		}
		if (Seg(30) && tt == 29) WalkTo(760, 1120);         // into old BLUE in 106: the mouth ends the level
	}

	// === MODE=2: the rules ===========================================================================================
	int drainAt, heard;
	const CISTERN_FLOOR = -120;
	string PumpBay() { let b = Basin(OUT_E); return b ? (b.Wet() ? String.Format("wet %.1f", b.w) : "dry") : "no basin"; }
	// a link this tic made by the door in frame f, its twin frame g, that runs enough to be heard at both
	// (water.zs, Running: more than 32 a tic; the tests run with -nosound, so the link is what is checked)
	bool RunningAt(int f, int g)
	{
		let wh = AjarWaterHandler.Get();
		if (wh) for (int i = 0; i < wh.linkF.Size(); i++) if (wh.linkF[i] == F(f) && wh.linkG[i] == F(g) && abs(wh.linkQ[i]) > 32) return true;
		return false;
	}
	// this tic's links of the basin tagged tag
	int LinkCount(int tag)
	{
		let wh = AjarWaterHandler.Get();
		int n = 0;
		if (wh) for (int i = 0; i < wh.linkA.Size(); i++) if (wh.linkA[i].Tag() == tag || wh.linkB[i].Tag() == tag) n++;
		return n;
	}
	int onDeck;
	double runV, diagV;        // the speeds a long run reaches, straight and with strafing (measured in the hall)
	void Rules(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		// the first tic (2026-12-04): GREEN hangs NOW in 101, a door like any; nothing in 121 or
		// 141, no old door; the plug before the brass door the wall; nothing said
		if (Seg(2) && tt == 1)
		{
			Check("greenIn101FromTheFirstTic", green.frame == F(101) && !green.IsOld() && !F(121).door && !F(141).door && Open(203) && OldCount() == 0, DoorsSaid());
			Check("causesAtTheStart", Cause(MOUTH).setting == 0 && Cause(HOIST).setting == 0 && Cause(VALVE).setting == 0 && FZ(2240, 448) == 16 && FZ(2240, OFF + 448) == 16 && FZ(2240, 2 * OFF + 448) == 16,
				MouthInfo() .. String.Format("; landing %.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
			Check("instituteStudiesDoorsFromTheFirstTic", Institute() && InstituteHung(), InstituteSaid() .. missing);
			Check("nothingOfADoorIn141AtTheStart", Shows(0) && LH().ShownParts() > 0 && NoticeShows(0) && CZ(464, 920) == 0 && CZ(320, 520) == 128 && CZ(320, OFF + 520) == 128 && !LH().saidFound, MouthInfo());
		}
		// bones as steps: a HellKnight killed THEN in the hall (where the valve's knight comes); its bones NOW a step
		if (At()) KillThen(1300, 200);
		if (Seg(10) && tt == 9) { let s = StepAt((1300, 200)); Check("bonesOfAKnightKilledThenAStepNow", IsKnightsStep(s), StepInfo(s)); ClearBones(); }
		// through GREEN in 101 NOW (a door like any): into the sump's bottom (101 at 0, 203 at -128)
		if (At()) Through(mo, 320, 852, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("throughGreenNowIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1 && Facing(mo, 270), Where(mo)); }
		// the ten-year door refused by frame A THEN and BEFORE (121, 141): it stays in the hands, nothing hung at either time
		if (At()) { InHand(ten); Use(mo, 320, OFF + 870, 90); }
		if (At()) Check("tenYearRefusedAt121", h.carried == ten && !F(121).door && !F(141).door && !tenShadow.frame && Said("The ten-year door does not fit this frame."), h.said .. "; " .. DoorsSaid());
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (At()) Check("tenYearRefusedAt141", h.carried == ten && !F(121).door && !F(141).door && !tenShadow.frame && Said("The ten-year door does not fit this frame.") && Cause(MOUTH).setting == 0, h.said .. "; " .. DoorsSaid());
		// the clocked door in 101 (GREEN taken out of it): its other leaf THEN in 121, as before; no colour door BEFORE: nothing changes
		if (At()) { ScriptHang(ten, 122); h.carried = null; InHand(green); InHand(clocked); Use(mo, 320, 870, 90); }
		if (At()) Check("clockedIn101LeafIn121", clocked.frame == F(101) && shadow.frame == F(121) && !h.carried && Cause(MOUTH).setting == 0, DoorsSaid());
		if (At()) { ScriptUnhang(clocked); PutBack(clocked); ScriptHang(green, 101); h.carried = null; }
		if (Seg(5) && tt == 4) Check("clockedIn101NothingFound", Shows(0) && !LH().saidFound && green.frame == F(101), MarksSaid());
		// (2026-12-05, PLAN.md "MAP24: found only once he has been away; the painting shows the pier") a door hung
		// BEFORE and taken again without the player leaving BEFORE: THEN and NOW follow it at once both ways; BEFORE
		// nothing is found and nothing is said, ever (BLUE in 144, the player in yard B)
		if (At()) { Pose(mo, 1792, 2 * OFF - 400, 270); InHand(blue); ScriptHang(blue, 144); h.carried = null; h.said = ""; }
		if (Seg(3) && tt == 2)
		{
			Check("hungBeforeLaterAtOnce", blue.frame == F(144) && ShowsBy(BY_D, 1, LATER) && Institute(), ByInfo() .. "; " .. InstituteSaid());
			Check("hungBeforeNotFoundWhileThere", ShowsBy(BY_D, 0, EARLY) && !LH().found && !LH().saidFound && !Said("found") && LH().Consistent(), ByInfo());
		}
		if (At()) { ScriptUnhang(blue); PutBack(blue); }
		if (Seg(3) && tt == 2) Check("hungAndTakenWithoutLeavingSaysNothing", !blue.frame && ShowsBy(BY_D, 0) && Institute() && !LH().found && !LH().saidFound && !Said("found") && LH().Consistent(), ByInfo());
		// GREEN hung BEFORE in 141 (by script): frame A's parts at once, the line; old GREEN in 121 and 101; the plug
		// opens
		if (At()) { Pose(mo, 320, 300, 90); ScriptHang(green, 141); }      // (out of room A: its line comes after)
		if (Seg(2) && tt == 1)
		{
			Check("greenIn141OldInBoth", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Open(243) && OldCount() == 2, DoorsSaid());
			Check("frameAAtOnceItsLine", Shows(1) && NoticeShows(1) && LH().saidFound && Said("A door was found here.") && Said("You left it hanging."), MarksSaid());
			Check("instituteTheSameWithGreenIn141", Institute(), InstituteSaid());
		}
		if (Seg(70) && tt == 69) Check("plugOpens", Cause(MOUTH).setting == 1 && CZ(464, 920) == 112 && !LH().saidHangs, MouthInfo());
		// room A NOW with old GREEN in 101: "Fifty years on it hangs / where you found it." (once)
		if (At()) Pose(mo, 320, 700, 90);
		if (Seg(5) && tt == 4) Check("saidFiftyYearsOnInRoomA", LH().saidHangs && Said("Fifty years on it hangs") && Said("where you found it."), MarksSaid());
		// rusted, NOW and THEN
		if (At()) Use(mo, 320, 870, 90);
		if (At()) Check("rustedNow", Said("Rusted to its frame.") && !h.carried, h.said);
		if (At()) Use(mo, 320, OFF + 870, 90);
		if (At()) Check("rustedThen", Said("Rusted to its frame.") && !h.carried, h.said);
		// through old GREEN: NOW into the sump's bottom, THEN into the store
		if (At()) Through(mo, 320, 852, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("throughOldGreenNowIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1 && Facing(mo, 270), Where(mo)); }
		if (At()) Through(mo, 320, OFF + 852, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("throughOldGreenThenIntoTheStore", InBox(mo, 1, 1024, 400, 1600, 1024) && abs(mo.pos.z) < 1, Where(mo)); }
		if (At()) Through(mo, 1184, OFF + 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("backFromTheStore", InBox(mo, 1, 128, 528, 512, 912), Where(mo)); }
		// the plug: GREEN taken from 141 (by script) while the player stands NOW in it: frame A's parts gone at once,
		// nothing said, the plug waits for him, then shuts; no way to the brass door
		if (At()) { Pose(mo, 464, 920, 90); InHand(green); h.said = ""; }
		if (Seg(2) && tt == 1)
		{
			Check("frameAGoneAtOnceNothingSaid", Shows(0) && NoticeShows(0) && !Said("found"), MarksSaid());
			Check("instituteTheSameWithoutGreen", Institute(), InstituteSaid());
		}
		if (Seg(99) && tt == 98) Check("plugWaitsForThePlayer", Cause(MOUTH).setting == 0 && CZ(464, 920) == 112 && mo.health > 0, MouthInfo());
		if (At()) Pose(mo, 320, 700, 90);
		if (Seg(100) && tt == 99) Check("plugShutNow", CZ(464, 920) == 0, MouthInfo());
		if (At()) WalkTo(464, 1000);
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("noWayToTheBrassDoor", mo.pos.y < 912, Where(mo)); }
		// GREEN hung back in 141 in play (the player BEFORE): frame A's parts THEN and NOW at once; BEFORE (pier A's
		// tag, the watchers, the brass pier) only once he has been away (2026-12-05); its line was said, not again
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (Seg(100))
		{
			if (tt == 0) Check("greenBackIn141", green.frame == F(141) && OldOf(121, 10, 223) && OldOf(101, 50, 203) && Cause(MOUTH).setting == 1, DoorsSaid());
			if (tt == 1) Check("frameAAgainThenAndNowAtOnce", ShowsLater(1) && ShowsEarly(0) && !Said("found") && Institute() && LH().Consistent(), MarksSaid());
			if (tt == 99) Check("plugOpenAgain", CZ(464, 920) == 112, MouthInfo());
		}
		if (At()) Pose(mo, 320, OFF + 300, 90);                 // (a tic THEN, the lobby)
		if (Seg(3) && tt == 2) { Check("frameAAgainOnceAwayNothingMoreSaid", Shows(1) && ShowsEarly(1) && !Said("found") && LH().Consistent(), MarksSaid()); Pose(mo, 320, 2 * OFF + 830, 90); }
		// the swaps: at 122 (GREEN for the ten-year door and back), at 123 (GREEN taken from 141 first: nothing
		// more said)
		if (At()) Use(mo, 320, 2 * OFF + 870, 90);
		if (Seg(2) && tt == 1) Check("eachLineOnce", Shows(0) && !Said("found"), MarksSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("swapAt122", green.frame == F(122) && h.carried == ten && !tenShadow.frame && OldOf(102, 40, 203) && !F(142).door && OldCount() == 1, DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Check("swapBackAt122", ten.frame == F(122) && tenShadow.frame == F(142) && h.carried == green && OldCount() == 0, DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("tenYearInto123", ten.frame == F(123) && tenShadow.frame == F(143) && green.frame == F(122), DoorsSaid());
		if (At()) Use(mo, 832, OFF + 534, 90);
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapAt123", green.frame == F(123) && h.carried == ten && OldOf(103, 40, 203) && !F(143).door, DoorsSaid());
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("swapBackAt123", ten.frame == F(123) && tenShadow.frame == F(143) && h.carried == green && OldCount() == 0, DoorsSaid());
		// the old door rule's refusal: GREEN BEFORE into 142 while the clocked door's leaf hangs THEN in 122
		if (At()) { ScriptHang(ten, 123); ScriptHang(clocked, 102); h.carried = green; }
		if (At()) Use(mo, 832, 2 * OFF + 534, 90);
		if (At()) Check("refusedALaterDoorIn122", h.carried == green && !F(142).door && shadow.frame == F(122) && Said("A door hangs in this frame at a later time."), DoorsSaid());
		// the clocked door at 123 THEN while old GREEN, GREEN's own old self, is all that fills its twin 103 (GREEN THEN
		// in 123): the swap goes through, the old self comes down with GREEN (PLAN.md, "The old door rule, mended",
		// 2026-11-28; it was refused until then); GREEN put back by script; rusted at 103 NOW
		if (At()) { PutBack(clocked); ScriptHang(ten, 122); ScriptHang(green, 123); InHand(clocked); }
		if (At()) Use(mo, 1792, OFF + 726, 90);
		if (At()) Check("clockedSwapsInForOldGreenInItsTwin", h.carried == green && clocked.frame == F(123) && shadow.frame == F(103) && OldCount() == 0 && !Said("At the other time a door hangs in this frame."), DoorsSaid());
		if (At()) { ScriptUnhang(clocked); PutBack(clocked); ScriptHang(green, 123); InHand(clocked); }
		if (At()) Use(mo, 1792, 726, 90);
		if (At()) Check("rustedInTheCistern", h.carried == clocked && OldOf(103, 40, 203) && Said("Rusted to its frame."), DoorsSaid());
		// the bars: the hall NOW does not lead into the cistern (walked at, and run at)
		if (At()) { PutBack(clocked); Pose(mo, 1792, 300, 90); WalkTo(1792, 640); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("barsHallNotIntoTheCistern", mo.pos.y < 384 && TimeOf(mo) == AjarThen.T_NOW, Where(mo)); }
		if (At()) { Pose(mo, 1700, 200, 60); Keys(RUNKEY, BT_JUMP); }
		if (Seg(50) && tt == 49) { Keys(); Check("barsRunAndJump", mo.pos.y < 384, Where(mo)); }
		if (At()) Pose(mo, 1792, OFF + 300, 90);
		if (At()) WalkTo(1712, OFF + 640);                    // (west of the belt: the crates stand on it, 1792)
		if (Seg(70) && tt == 69) { walking = false; Keys(); Check("pumpBayOpenThen", InBox(mo, 1, 1664, 384, 1920, 768) && mo.pos.z < -100, Where(mo)); }
		// the cistern entered and left through old GREEN in 103 (GREEN THEN in 123): from the sump's bottom, and back
		if (At()) Through(mo, 1184, 964, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheCisternThroughOldGreen", InBox(mo, 0, 1664, 384, 1920, 768) && abs(mo.pos.z + 120) < 1 && Facing(mo, 270), Where(mo)); }
		if (At()) Through(mo, 1792, 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("outOfTheCisternIntoTheSump", InSump(mo) && abs(mo.pos.z - BOTTOM) < 1, Where(mo)); }
		// ... and through the clocked door hung THEN in 123 (its leaf NOW in 103)
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(clocked, 123); h.carried = null; }
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheCisternByTheClockedDoor", InBox(mo, 0, 1664, 384, 1920, 768) && shadow.frame == F(103), Where(mo) .. "; " .. DoorsSaid()); }
		if (At()) Through(mo, 1792, 708, 90);
		if (Seg(24) && tt == 23) { Keys(); Check("outOfTheCisternByTheClockedDoor", InBox(mo, 1, 1664, 384, 1920, 768), Where(mo)); }
		if (At()) { PutBack(clocked); ScriptHang(green, 123); h.carried = null; }
		// the water: the valve open (by script); the cistern full; through old GREEN in 103 the sump fills
		if (At()) { PutBack(clocked); Set(VALVE, 1); fullAt = -1; Pose(mo, 1184, 420, 90); }
		if (Seg(1050))
		{
			if (fullAt < 0 && sump.w >= BOTTOM + 95.5) fullAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpFillsThroughOldGreenIn103", abs(cistern.w + 24) < 0.01 && abs(sump.w - (BOTTOM + 96)) < 0.6 && Cause(VALVE).setting == 1,
				String.Format("full in %d tics; %s", fullAt, Water()));
		}
		if (At()) Pose(mo, 1300, 700, 90);
		if (Seg(3) && tt == 2) Check("sumpUnderWaterNow", mo.waterlevel >= 2, String.Format("waterlevel %d", mo.waterlevel));
		if (At()) Pose(mo, 1300, OFF + 700, 90);
		if (Seg(3) && tt == 2) Check("storeDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN);
		if (At()) Pose(mo, 1712, OFF + 640, 90);
		if (Seg(3) && tt == 2) Check("pumpBayDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN);
		// GREEN taken from 123: the sump keeps its water (water.zs keeps no history)
		if (At()) ScriptUnhang(green);
		if (Seg(70) && tt == 69) Check("theSumpKeepsItsWater", OldCount() == 0 && abs(sump.w - (BOTTOM + 96)) < 0.6, Water());
		// water goes through the clocked door (PLAN.md, "Water goes through the clocked door", 2026-11-28): hung in
		// 123 / 103 with the valve open, the cistern NOW runs out through it into the pump bay THEN, an outfall,
		// within the cause's time (64 tics), the door's water running at both frames; the pump bay stays dry
		if (At()) { PutBack(green); ScriptHang(clocked, 123); h.carried = null; Pose(mo, 1712, OFF + 600, 90); drainAt = -1; heard = 0; }
		if (Seg(70))
		{
			if (drainAt < 0 && !cistern.Wet()) drainAt = tt;
			if (tt < 40 && RunningAt(123, 103)) heard++;
			if (tt == 20) Info(String.Format("t+20 %s; pump bay THEN %s", Water(), PumpBay()));
			if (tt == 69) Check("cisternRunsOutThroughTheClockedDoor", clocked.frame == F(123) && shadow.frame == F(103) && !cistern.Wet() && abs(cistern.w - CISTERN_FLOOR) < 0.01 && drainAt >= 0 && drainAt <= 66 && heard > 0,
				String.Format("dry in %d tics, water running at 123 and 103 for %d of its first 40 tics; %s", drainAt, heard, Water()));
		}
		if (Seg(3) && tt == 2) Check("pumpBayStaysDryThen", mo.waterlevel == 0 && TimeOf(mo) == AjarThen.T_THEN && PumpBay() == "dry", String.Format("waterlevel %d; pump bay %s", mo.waterlevel, PumpBay()));
		if (At()) Pose(mo, 1792, OFF + 718, 90);
		if (Seg(30)) Keys(WALKKEY);
		if (At()) { Keys(); Check("throughTheClockedDoorOntoADryFloorNow", InBox(mo, 0, 1664, 384, 1920, 768) && mo.waterlevel == 0 && abs(mo.pos.z - CISTERN_FLOOR) < 1, Where(mo) .. String.Format(", waterlevel %d", mo.waterlevel)); }
		// the clocked door taken down again: the cistern back at 96 in the same time
		if (At()) { Pose(mo, 1184, 420, 90); PutBack(clocked); fullAt = -1; }
		if (Seg(70))
		{
			if (fullAt < 0 && abs(cistern.w + 24) < 0.01) fullAt = tt;
			if (tt == 69) Check("cisternFullAgain", abs(cistern.w + 24) < 0.01 && fullAt >= 0 && fullAt <= 66, String.Format("full in %d tics; %s", fullAt, Water()));
		}
		// the ten-year door in 123 (THEN to BEFORE: yard B is no basin): no link, the cistern stays full
		if (At()) ScriptHang(ten, 123);
		if (Seg(70) && tt == 69) Check("tenYearIn123NoLink", ten.frame == F(123) && tenShadow.frame == F(143) && abs(cistern.w + 24) < 0.01 && LinkCount(cistern.Tag()) == 0,
			String.Format("links %d; %s", LinkCount(cistern.Tag()), Water()));
		if (At()) ScriptHang(ten, 122);
		// drained: GREEN hung THEN in 125 (by script), old GREEN NOW in 105, the lobby's outfall room
		if (At()) { PutBack(clocked); ScriptHang(green, 125); drainAt = -1; }
		if (Seg(1050))
		{
			if (drainAt < 0 && !sump.Wet()) drainAt = tt;
			if (tt % 140 == 0) Info(String.Format("t+%d %s", tt, Water()));
			if (tt == 1049) Check("sumpDrainsThroughOldGreenIn105", OldOf(105, 40, 203) && !sump.Wet() && abs(cistern.w + 24) < 0.01, String.Format("dry in %d tics; %s", drainAt, Water()));
		}
		if (At()) Pose(mo, 32, 256, 180);
		if (Seg(3) && tt == 2) Check("theLobbyStaysDry", mo.waterlevel == 0, String.Format("waterlevel %d", mo.waterlevel));
		// key 2 not reachable dry: off the landing at a run; from the stair's foot at a run; along the bottom to the ledge
		if (At()) { ScriptUnhang(green); PutBack(green); sump.w = BOTTOM - 32; Pose(mo, 1520, 420, 90); Keys(RUNKEY); }
		if (Seg(70) && tt == 69) { Keys(); Check("offTheLandingIntoThePit", !Has(mo, 2) && mo.pos.z < BOTTOM + 1 && mo.pos.y < 870, Where(mo)); }
		if (At()) { Pose(mo, 1056, 690, VectorAngle(1500 - 1056, 940 - 690)); Keys(RUNKEY); }
		if (Seg(70) && tt == 69) { Keys(); Check("fromTheStairsFoot", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1520, 420, 90); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheLanding", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1056, 456, VectorAngle(1500 - 1056, 940 - 456)); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheStairsTop", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1056, 690, VectorAngle(1500 - 1056, 940 - 690)); Keys(RUNKEY, BT_JUMP); }
		if (Seg(70) && tt == 69) { Keys(); Check("runningJumpFromTheStairsFoot", !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		if (At()) { Pose(mo, 1500, 820, 90); WalkTo(1500, 950); }
		if (Seg(50) && tt == 49) { walking = false; Keys(); Check("notUpTheLedgeDry", !Has(mo, 2) && mo.pos.z < BOTTOM + 1 && mo.pos.y < 864, Where(mo)); }
		// the hoist: down, the landing a drop; its lever BEFORE (dead THEN and NOW); up, the landing at all times
		if (At()) { Pose(mo, 2112, 448, 0); WalkTo(2400, 448); }
		if (Seg(80) && tt == 79) { walking = false; Keys(); Check("noLandingWhileDown", mo.pos.x < 2310 && mo.pos.z < 17, Where(mo)); }
		// the hoist down, NOW and THEN: from the back of the stair's top straight at the gallery, at a run, then
		// running and strafing at once on the diagonal (the fastest a player goes): into the shaft, never onto the
		// gallery (before 2026-11-28 both sides stood at 128 and a run crossed the 128 of the shaft). The stair's top
		// is too short to come up to speed on, so each run starts at the speed a long run reaches (measured first,
		// in the hall): as if the player had come onto the top already running flat out
		if (At()) { Pose(mo, 700, 200, 0); Keys(RUNKEY); }
		if (Seg(60) && tt == 59) { runV = mo.vel.xy.Length(); Keys(); }
		if (At()) { Pose(mo, 700, 200, VectorAngle(RUNKEY, SIDERUNKEY)); Keys(RUNKEY, 0, SIDERUNKEY); }
		if (Seg(60) && tt == 59) { diagV = mo.vel.xy.Length(); Keys(); Info(String.Format("flat out: running %.2f a tic, running and strafing %.2f", runV, diagV)); }
		for (int t = 0; t < 2; t++)
		{
			if (At())
			{
				Check(t ? "stairTopThen" : "stairTopNow", Cause(HOIST).setting == 0 && FZ(2112, t * OFF + 448) == STAIRTOP_Z && FZ(2240, t * OFF + 448) == DECK_DOWN && FZ(2400, t * OFF + 448) == GALLERY_Z,
					String.Format("top %.0f, deck %.0f, gallery %.0f", FZ(2112, t * OFF + 448), FZ(2240, t * OFF + 448), FZ(2400, t * OFF + 448)));
				Pose(mo, 2066, t * OFF + 448, 0);
				mo.vel = (runV, 0, 0);
				Keys(RUNKEY);
			}
			if (Seg(70) && tt == 69) { Keys(); Check(t ? "runAcrossTheShaftThenFails" : "runAcrossTheShaftNowFails", InBox(mo, t, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_DOWN) < 1, Where(mo)); }
			if (At()) { Pose(mo, 2066, t * OFF + 448, VectorAngle(RUNKEY, SIDERUNKEY)); mo.vel = (diagV, 0, 0); Keys(RUNKEY, 0, SIDERUNKEY); }
			if (Seg(70) && tt == 69) { Keys(); Check(t ? "diagonalRunAcrossTheShaftThenFails" : "diagonalRunAcrossTheShaftNowFails", InBox(mo, t, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_DOWN) < 1, Where(mo)); }
		}
		if (At()) Use(mo, 2054, 2 * OFF + 448, 0);
		if (Seg(90))
		{
			if (tt == 0) Check("hoistLeverBefore", Cause(HOIST).setting == 1);
			if (tt == 89) Check("landingAtAllThreeTimes", FZ(2240, 448) == DECK_UP && FZ(2240, OFF + 448) == DECK_UP && FZ(2240, 2 * OFF + 448) == DECK_UP,
				String.Format("%.0f %.0f %.0f", FZ(2240, 448), FZ(2240, OFF + 448), FZ(2240, 2 * OFF + 448)));
		}
		if (At()) { Pose(mo, 2112, 448, 0); WalkTo(2400, 448); onDeck = 0; }
		if (Seg(80))
		{
			if (InBox(mo, 0, 2176, 384, 2304, 512) && abs(mo.pos.z - DECK_UP) < 1) onDeck++;
			if (tt == 79) Check("stairTopDeckGalleryInTwoSteps", onDeck > 0 && abs(mo.pos.z - GALLERY_Z) < 1, String.Format("%d tics on the deck at %d", onDeck, DECK_UP));
		}
		if (At()) Check("acrossTheLandingNow", InBox(mo, 0, 2304, 384, 2560, 704) && abs(mo.pos.z - 128) < 1 && mo.FindInventory("RocketLauncher") == null, Where(mo));
		if (At()) WalkTo(2496, 640);
		if (Seg(50) && tt == 49) Check("rocketLauncherNow", mo.FindInventory("RocketLauncher") != null, Where(mo));
		if (At()) { Set(VALVE, 0); Use(mo, 2530, 608, 0); }
		if (Seg(10) && tt == 9) Check("valveLeverDeadNow", Cause(VALVE).setting == 0);
		// the megasphere: the ten-year door in 144 BEFORE (its leaf THEN in 124)
		if (At()) { ScriptHang(ten, 144); h.carried = null; }
		if (At()) Check("tenYearIn144", ten.frame == F(144) && tenShadow.frame == F(124), DoorsSaid());
		if (At()) Through(mo, 1792, 2 * OFF - 452, 270);
		if (Seg(24) && tt == 23) { Keys(); Check("intoTheStrongroomThen", InStrong(mo, 1), Where(mo)); WalkTo(1792, OFF - 300); }
		if (Seg(50) && tt == 49) Check("megasphereThen", mo.health >= 200, String.Format("health %d", mo.health));
		// === the way out built (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago") =====================
		if (At()) { ScriptHang(ten, 122); h.carried = null; }
		if (At()) Check("nightRoomUnbuilt", BlueLeans() && !F(106).door && !F(126).door && !F(146).door && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		// the hatch (2026-12-05; until then the grille's gap): BLUE in hand, it stops the player, from the vestibule and
		// from the night room; with empty hands he goes through, both ways
		if (At()) { InHand(blue); Pose(mo, 464, 956, 90); WalkTo(464, 1100); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("hatchStopsBlue", InVest(mo) && h.carried == blue, Where(mo) .. "; said: " .. h.said); }
		if (At()) { Pose(mo, 464, 1100, 270); WalkTo(464, 956); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("hatchStopsBlueFromTheNightRoom", InNight(mo) && h.carried == blue, Where(mo) .. "; said: " .. h.said); }
		if (At()) { PutBack(blue); Pose(mo, 464, 956, 90); WalkTo(464, 1100); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("hatchLetsEmptyHandsThrough", InNight(mo) && !h.carried, Where(mo)); }
		if (At()) { Pose(mo, 464, 1100, 270); WalkTo(464, 956); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("hatchBackEmptyHanded", InVest(mo), Where(mo)); }
		// (the vestibule an L, 2026-12-05) BLUE's corner with the brass door shut: the column before the door is 32 deep
		// then (between the leaf and the hatch), and a walk from the corner stops at its edge; the door is opened by
		// USE from where he stands (its face within reach), and then the column is 48 deep and he walks to the hatch
		// (as in play: GREEN in 141, the plug open; with it shut the leaf has nowhere to rise to)
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH)); Pose(mo, 536, 940, 120); WalkTo(464, 1100); }
		if (Seg(90) && tt == 89) { walking = false; Keys(); Check("fromBluesCornerDoorShutStopsAtTheColumn", !InNight(mo) && InVest(mo) && CZ(464, 936) == 0, Where(mo) .. String.Format("; the leaf's ceiling %.0f", CZ(464, 936))); }
		if (At()) Use(mo, 520, 960, 210);
		if (Seg(40) && tt == 39) { Check("theDoorOpenedFromBluesCorner", CZ(464, 936) > 64, String.Format("the leaf's ceiling %.0f", CZ(464, 936))); WalkTo(464, 1100); }
		if (Seg(90) && tt == 89) { walking = false; Keys(); Check("thenFromBluesCornerToTheHatch", InNight(mo), Where(mo)); }
		if (At()) { ScriptUnhang(green); PutBack(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		// the night room clean: from BLUE's far side to the brass frame on foot, nothing across it (a walk ends about 16
		// short of its mark)
		if (At()) { Pose(mo, 420, 1060, 0); WalkTo(640, 1060); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("nothingAcrossTheNightRoom", InNight(mo) && mo.pos.x > 600, Where(mo)); }
		if (At()) { Pose(mo, 640, 1220, 180); WalkTo(420, 1220); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("nothingAcrossTheNightRoomNorth", InNight(mo) && mo.pos.x < 450, Where(mo)); }
		// the pane (2026-12-11, PLAN.md "The way out's brass frame with a pane: MAP24"): BLUE's far side 202 is
		// behind a pane of glass in the room's west mouth (x 368, y 1088..1152; the far side's portal 16 behind it). BLUE
		// hung NOW in 105 (the lobby's west wall): through it into the recess behind the pane; walked at straight and
		// aslant, and run at through BLUE from the lobby, nobody passes into the room; the brass frame is seen through it;
		// a bullet does not pass; back through BLUE turned round
		if (At()) { PutBack(green); PutBack(blue); ScriptHang(blue, 105); h.carried = null; paneMax = -99999; }
		if (At()) Check("blueIn105", blue.frame == F(105) && !h.carried, DoorsSaid());
		if (At()) Through(mo, 100, 256, 180);
		if (Seg(60)) { TrackPane(mo); if (tt == 59) { Keys(); Check("throughBlueIntoTheRecessBehindThePane", InRecess(mo) && paneMax < 368, Where(mo) .. PaneSaid()); } }
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, 30); Keys(WALKKEY); }
		if (Seg(40)) { TrackPane(mo); if (tt == 39) { Keys(); Check("thePaneStopsAWalkAslant", InRecess(mo) && paneMax < 368, Where(mo) .. PaneSaid()); } }
		if (At()) { Pose(mo, 200, 256, 180); Keys(RUNKEY); }
		if (Seg(60)) { TrackPane(mo); if (tt == 59) { Keys(); Check("thePaneStopsARun", InRecess(mo) && paneMax < 368, Where(mo) .. PaneSaid()); } }
		if (At())
		{
			bool fr = F(106) && mo.CheckSight(F(106), SF_IGNOREVISIBILITY);
			Check("theBrassFrameIsSeenThroughThePane", fr, Where(mo) .. String.Format("; the frame 106 at (%.0f,%.0f)", F(106).pos.x, F(106).pos.y));
			paneZombie = Actor.Spawn("ZombieMan", (568, mo.pos.y, 0));
			paneZombie.angle = 180;
			kept.Push(paneZombie);
			paneZombie0 = paneZombie.health;
			mo.angle = 0; mo.pitch = 0;
			Actor puff = mo.LineAttack(0, 1024, 0, 50, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
			panePuff = puff ? Where(puff) : "none (it hit nothing, or the zombie)";
			panePuffX = puff ? puff.pos.x : 99999;
		}
		if (Seg(3) && tt == 2)
		{
			Check("aShotDoesNotPassThePane", paneZombie && paneZombie.health == paneZombie0 && panePuffX < 369, String.Format("the zombie at %s, health %d of %d; the bullet's puff at %s",
				paneZombie ? Where(paneZombie) : "gone", paneZombie ? paneZombie.health : 0, paneZombie0, panePuff));
			if (paneZombie) { kept.Delete(kept.Find(paneZombie)); paneZombie.ClearCounters(); paneZombie.Destroy(); }
		}
		if (At()) { Pose(mo, mo.pos.x, mo.pos.y, 180); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("backThroughBlueIntoTheLobby", InBox(mo, 0, 0, 0, 640, 512) && !InNight(mo), Where(mo)); }
		if (At()) { ScriptUnhang(blue); PutBack(blue); }
		// 106 NOW takes any door since 2026-12-11 (plain brass, BLUE's alone and inlaid BLUE until then): GREEN hung there
		// makes no way out, BLUE swapped in for it makes it (both mouths an exit, the pane walked into as well), both put
		// back by script. The clocked door hangs there too, and its leaf THEN fills 126 (which takes BLUE alone from its
		// own side). In play nobody brings a door into the night room NOW (the hatch takes empty hands, BLUE's far side
		// is behind the pane): the frame's rule, posed. 126 THEN and 146 BEFORE still take BLUE only
		if (At()) { InHand(green); Use(mo, 646, 1120, 0); }
		if (At()) Check("takes106GreenNoWayOut", !h.carried && F(106).door == green && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		if (Seg(5)) {}
		if (At()) { InHand(blue); Use(mo, 646, 1120, 0); }
		if (At()) Check("blueSwappedInFor106GreenTheWayOut", h.carried == green && F(106).door == blue && h.wayOutBuilt && MouthsExit(), DoorsSaid() .. "; " .. Mouths());
		if (Seg(5)) {}
		if (At()) { PutBack(green); PutBack(blue); }
		if (At()) Check("106EmptyAgain", !F(106).door && !h.carried && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		if (At()) { InHand(clocked); Use(mo, 646, 1120, 0); }
		if (At()) Check("takes106ClockedItsLeafIn126", !h.carried && F(106).door == clocked && shadow.frame == F(126) && !h.wayOutBuilt, DoorsSaid());
		if (Seg(5)) {}
		if (At()) Use(mo, 646, 1120, 0);
		if (At()) Check("clockedTakenDownFrom106", h.carried == clocked && !F(106).door && !F(126).door, DoorsSaid());
		if (Seg(5)) {}
		if (At()) { InHand(green); Use(mo, 646, OFF + 1120, 0); }
		if (At()) Check("refuses126Green", h.carried == green && !F(126).door && Said("This frame takes"), h.said);
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("refuses146Green", h.carried == green && !F(146).door && Said("This frame takes"), h.said);
		// BLUE hung BEFORE in 146 in play: old BLUE in 126 and 106, the room open onto itself, both mouths an exit
		if (At()) { InHand(blue); Use(mo, 646, 2 * OFF + 1120, 0); }
		if (At()) Check("blueIn146OldBlueIn126And106", blue.frame == F(146) && !h.carried && OldOfDoor(blue, 126, 10, 222) && OldOfDoor(blue, 106, 50, 202),
			DoorsSaid());
		if (At()) Check("theMouthsEndTheLevel", h.wayOutBuilt && MouthsExit() && Open(202) && Open(106), Mouths());
		if (Seg(5) && tt == 4) Check("saidOpenedOntoItself", Said("The night room has opened onto itself."), h.said);
		// ... and taken down again BEFORE: the old selves gone, the room shut again, the frame's use line back
		if (At()) Use(mo, 646, 2 * OFF + 1120, 0);
		if (At()) Check("blueTakenDownTheRoomShut", h.carried == blue && !F(146).door && !F(126).door && !F(106).door && !h.wayOutBuilt && MouthsShut(), DoorsSaid() .. "; " .. Mouths());
		if (Seg(5) && tt == 4) Check("saidEmptyAgain", Said("The brass frame is empty again."), h.said);
		if (At()) { PutBack(blue); Use(mo, 646, 1120, 0); }
		if (At()) Check("theEmptyBrassFrameAgain", !h.carried && !F(106).door && Said("An empty frame."), h.said);
		if (At()) { Pose(mo, 620, 1120, 0); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("noWayOutByTheEmptyFrame", InBox(mo, 0, 528, 992, 760, 1248), Where(mo)); }
		// old BLUE NOW in the cistern's frame 103 (BLUE hung THEN in 123), the valve open: the cistern runs out through
		// it into the night room's grate (an outfall), within the cause's time; the night room stays dry
		if (At()) { Set(VALVE, 1); Pose(mo, 420, 1120, 180); }
		if (Seg(70) && tt == 69) Check("cisternFullForBlue", abs(cistern.w + 24) < 0.01, Water());
		if (At()) { ScriptHang(blue, 123); h.carried = null; drainAt = -1; heard = 0; }
		if (Seg(70))
		{
			if (drainAt < 0 && !cistern.Wet()) drainAt = tt;
			if (tt < 40 && RunningOutTo(103, OUT_N)) heard++;
			if (tt == 69) Check("cisternRunsOutIntoTheNightRoom", OldOfDoor(blue, 103, 40, 202) && !cistern.Wet() && abs(cistern.w - CISTERN_FLOOR) < 0.01 && drainAt >= 0 && drainAt <= 66 && heard > 0,
				String.Format("dry in %d tics, running from 103 to the grate for %d of its first 40 tics; %s", drainAt, heard, Water()));
		}
		if (Seg(3) && tt == 2) { let n = Basin(OUT_N); Check("theNightRoomStaysDry", mo.waterlevel == 0 && n && !n.Wet() && InNight(mo), String.Format("waterlevel %d", mo.waterlevel)); }
		if (At()) { ScriptUnhang(blue); PutBack(blue); fullAt = -1; }
		if (Seg(70))
		{
			if (fullAt < 0 && abs(cistern.w + 24) < 0.01) fullAt = tt;
			if (tt == 69) Check("cisternFullAgainAfterBlue", abs(cistern.w + 24) < 0.01 && fullAt >= 0 && OldCount() == 0, String.Format("full in %d tics; %s", fullAt, Water()));
		}
		if (At()) Set(VALVE, 0);
		// BLUE hung in 141 (by script; the way through never has it there) is a door found too: frame A's parts, the
		// plug, the last fight; the Institute's dressing the same with it, with none and with GREEN
		if (At()) { PutBack(green); PutBack(blue); ScriptHang(blue, 141); }
		if (At()) Check("instituteTheSameWithBlueIn141", blue.frame == F(141) && Institute(), InstituteSaid() .. "; " .. DoorsSaid());
		if (At()) Check("frameAWithBlueIn141", Shows(1) && Wants() == 1, MarksSaid());
		if (Seg(70) && tt == 69) Check("plugOpenWithBlueIn141", Cause(MOUTH).setting == 1 && CZ(464, 920) == 112, MouthInfo());
		// the brass door in room A's north wall (with a door in 141) has no lock: opened with no key in hand
		if (At()) Use(mo, 464, 880, 90);
		if (Seg(40) && tt == 39) Check("brassDoorNeedsNoKeys", CZ(464, 936) > 64 && !Has(mo, 1) && !Has(mo, 2), String.Format("ceiling %.0f", CZ(464, 936)));
		if (At()) { ScriptUnhang(blue); PutBack(blue); Pose(mo, 320, 300, 90); }
		if (At()) Check("instituteTheSameWith141Empty", !F(141).door && Institute(), InstituteSaid());
		if (At()) Check("frameAWith141Empty", Shows(0) && Wants() == 0, MarksSaid());
		if (At()) { ScriptHang(green, 141); h.carried = null; }
		if (At()) Check("frameAWithGreenIn141", green.frame == F(141) && Shows(1) && Institute(), MarksSaid());
		// the plot's gate BEFORE: locked with keys 1 and 2 from both sides; the plot not entered while it is shut
		if (At()) { ScriptUnhang(green); h.carried = null; PutBack(green); Pose(mo, 320, 2 * OFF + 400, 90); WalkTo(320, 2 * OFF + 700); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("plotShutWithoutKeys", mo.pos.y < 2 * OFF + 528 && !Open(GATE_LINE) && GateIs("AJLHGS"), Where(mo) .. "; " .. GateSaid()); }
		if (At()) Use(mo, 320, 2 * OFF + 488, 90);
		if (Seg(5) && tt == 4) Check("gateLockedFromOutside", !Open(GATE_LINE), GateSaid());
		if (At()) { mo.GiveInventory("AjarKey1", 1); Use(mo, 320, 2 * OFF + 488, 90); }
		if (Seg(5) && tt == 4) Check("gateLockedWithKey1Only", !Open(GATE_LINE), GateSaid());
		if (At()) { mo.TakeInventory("AjarKey1", 1); Pose(mo, 320, 2 * OFF + 568, 270); Use(mo, 320, 2 * OFF + 568, 270); }
		if (Seg(5) && tt == 4) Check("gateLockedFromInside", !Open(GATE_LINE), GateSaid());
		if (At()) { mo.GiveInventory("AjarKey1", 1); mo.GiveInventory("AjarKey2", 1); Use(mo, 320, 2 * OFF + 568, 270); }
		if (Seg(5) && tt == 4) Check("gateOpensFromInsideWithKeys1And2", Open(GATE_LINE) && GateIs("AJLHGO"), GateSaid());
		if (At()) WalkTo(320, 2 * OFF + 400);
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("outOfThePlotByTheOpenGate", InBox(mo, 2, 128, 0, 512, 512), Where(mo)); }
		if (At()) { mo.TakeInventory("AjarKey1", 1); mo.TakeInventory("AjarKey2", 1); }
		Found(mo);
		if (At()) Done();
	}

	// --- a door found in any pier (2026-12-05; PLAN.md, "MAP24: found in any pier, the string moved by hand, a clean
	// night room"): a colour door left BEFORE in 142, 143 or 144 gives that pier its tag and the card beside its frame THEN
	// and NOW, in 146 nothing; never room A's, never a line, and the Institute's dressing stays as it is (2026-12-23)
	void Found(Actor mo)
	{
		if (At()) { ScriptUnhang(green); PutBack(green); PutBack(blue); PutBack(clocked); ScriptHang(ten, 122); h.carried = null; Pose(mo, 320, 300, 90); }
		if (Seg(70) && tt == 69) Check("foundNowhereAtFirst", Shows(0) && ShowsBy(BY_C, 0) && ShowsBy(BY_D, 0) && ShowsBy(BY_E, 0) && CZ(464, 920) == 0 && LH().Consistent(), ByInfo());
		// GREEN in 144 (D): pier D's tag and card; room A an ordinary room, no brass door, the plug down
		if (At()) { ScriptHang(green, 144); h.carried = null; h.said = ""; }
		if (Seg(3) && tt == 2)
		{
			Check("greenIn144ItsOwn", green.frame == F(144) && Institute() && ShowsBy(BY_D, 1) && ShowsBy(BY_C, 0) && ShowsBy(BY_E, 0) && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
			Check("greenIn144RoomAOrdinary", ShowsBy(BY_A, 0) && NoticeShows(0) && Cause(MOUTH).setting == 0 && Wants() == 0, ByInfo());
			Check("greenIn144NothingMoreSaid", !Said("found"), ByInfo());
		}
		if (Seg(70) && tt == 69) Check("greenIn144ThePlugDown", CZ(464, 920) == 0 && Cause(MOUTH).setting == 0, ByInfo());
		if (At()) { Pose(mo, 464, 880, 90); WalkTo(464, 1000); }
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("greenIn144NoBrassDoor", mo.pos.y < 912, Where(mo)); }
		if (At()) { ScriptUnhang(green); PutBack(green); }
		if (Seg(3) && tt == 2) Check("greenFrom144AllBack", Shows(0) && ShowsBy(BY_D, 0) && Institute() && LH().Consistent() && !Said("found"), ByInfo() .. "; " .. InstituteSaid());
		// GREEN in 143 (E)
		if (At()) { ScriptHang(green, 143); h.carried = null; }
		if (Seg(3) && tt == 2) Check("greenIn143ItsOwn", green.frame == F(143) && ShowsBy(BY_E, 1) && ShowsBy(BY_C, 0) && ShowsBy(BY_D, 0) && ShowsBy(BY_A, 0) && Cause(MOUTH).setting == 0 && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) { ScriptUnhang(green); PutBack(green); }
		if (Seg(3) && tt == 2) Check("greenFrom143AllBack", Shows(0) && ShowsBy(BY_E, 0) && LH().Consistent(), ByInfo());
		// GREEN in 142 (C): the ten-year door moved to 123 first (its other leaf was in 142)
		if (At()) { ScriptHang(ten, 123); h.carried = null; ScriptHang(green, 142); h.carried = null; }
		if (Seg(3) && tt == 2) Check("greenIn142ItsOwn", green.frame == F(142) && ShowsBy(BY_C, 1) && ShowsBy(BY_D, 0) && ShowsBy(BY_E, 0) && ShowsBy(BY_A, 0) && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(ten, 122); h.carried = null; }
		if (Seg(3) && tt == 2) Check("greenFrom142AllBack", Shows(0) && ShowsBy(BY_C, 0) && LH().Consistent(), ByInfo());
		// the ten-year door is no colour door: in 124, its leaf in 144, nothing is found
		if (At()) { ScriptHang(ten, 124); h.carried = null; }
		if (Seg(3) && tt == 2) Check("tenYearIn144NotFound", ten.frame == F(124) && F(144).door == tenShadow && Shows(0) && ShowsBy(BY_D, 0) && LH().Consistent(), ByInfo());
		if (At()) { ScriptHang(ten, 122); h.carried = null; }
		// BLUE in the brass pier 146: nothing (the brass pier itself is frame A's: plain)
		if (At()) { ScriptHang(blue, 146); h.carried = null; }
		if (Seg(3) && tt == 2) Check("blueIn146NothingFound", blue.frame == F(146) && Institute() && ShowsBy(BY_A, 0) && Cause(MOUTH).setting == 0 && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) { ScriptUnhang(blue); PutBack(blue); }
		if (Seg(3) && tt == 2) Check("blueFrom146AllBack", Shows(0) && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		// GREEN in 141 and in 144 at once: frame A's parts, not pier D's; 141 emptied, BLUE in 144: D's alone
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		if (Seg(3) && tt == 2) Check("greenIn141FrameAOnly", Shows(1) && ShowsBy(BY_D, 0) && LH().Consistent(), ByInfo());
		if (At()) { ScriptUnhang(green); PutBack(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); InHand(blue); ScriptHang(blue, 144); h.carried = null; }
		if (Seg(3) && tt == 2) Check("blueIn144PierDsOwn", ShowsBy(BY_D, 1) && ShowsBy(BY_A, 0) && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) { ScriptUnhang(blue); PutBack(blue); }
		// (2026-12-05) found only once he has been away: GREEN hung in 144, then in 141, with the player BEFORE before
		// the pier: THEN's and NOW's parts at once, the pier's own BEFORE not; a tic at another time and back: there;
		// taken: gone at once
		if (At()) { Pose(mo, 1792, 2 * OFF - 400, 270); ScriptHang(green, 144); h.carried = null; }
		if (Seg(3) && tt == 2) Check("pierDHungWhileBeforeNoTag", green.frame == F(144) && ShowsBy(BY_D, 1, LATER) && ShowsBy(BY_D, 0, EARLY) && !(LH().found & BY_D) && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) Pose(mo, 1792, OFF - 300, 270);                // (THEN, the strongroom)
		if (Seg(2) && tt == 1) Pose(mo, 1792, 2 * OFF - 400, 270);
		if (Seg(3) && tt == 2) Check("pierDTagOnceAway", TimeOf(mo) == AjarThen.T_BEFORE && ShowsBy(BY_D, 1) && (LH().found & BY_D) && LH().Consistent(), ByInfo());
		if (At()) { ScriptUnhang(green); PutBack(green); }
		if (Seg(2) && tt == 1) Check("pierDTagGoneAtOnce", ShowsBy(BY_D, 0) && !LH().found && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) { Pose(mo, 320, 2 * OFF + 830, 90); ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		if (Seg(3) && tt == 2) Check("pierAHungWhileBeforeNoTag", green.frame == F(141) && ShowsLater(1) && ShowsEarly(0) && ShowsBy(BY_A, 0, EARLY) && !(LH().found & BY_A) && Institute() && LH().Consistent(), ByInfo() .. "; " .. InstituteSaid());
		if (At()) Pose(mo, 320, 300, 90);                        // (NOW, the lobby)
		if (Seg(2) && tt == 1) Pose(mo, 320, 2 * OFF + 830, 90);
		if (Seg(3) && tt == 2) Check("pierATagOnceAway", TimeOf(mo) == AjarThen.T_BEFORE && Shows(1) && ShowsEarly(1) && (LH().found & BY_A) && LH().Consistent(), ByInfo());
		if (At()) { ScriptUnhang(green); PutBack(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		if (Seg(2) && tt == 1) Check("pierATagGoneAtOnce", Shows(0) && !LH().found && LH().Consistent(), ByInfo());
		if (Seg(3) && tt == 2) Check("eachLineStillOnce", Shows(0) && LH().saidFound && !Said("found") && LH().Consistent(), ByInfo());
	}
	// a link this tic from the door in frame f into the basin tagged tag, that runs enough to be heard
	bool RunningOutTo(int f, int tag)
	{
		let wh = AjarWaterHandler.Get();
		if (wh) for (int i = 0; i < wh.linkF.Size(); i++)
			if (wh.linkF[i] == F(f) && (wh.linkA[i].Tag() == tag || wh.linkB[i].Tag() == tag) && abs(wh.linkQ[i]) > 32) return true;
		return false;
	}

	// === MODE=6: the second version (PLAN.md, "MAP24 "Left Hanging": the second version, as decided") ==============
	// The belt THEN and its heap NOW in each of the belt's states; the crates through the doors in 123; the climb to
	// the alcove dry and full, not by swimming; key 2 from no tier; the heap rising and going under the player.
	const ALCOVE = 14; const BELT_RUN = 15; const HEAP = 16; const LINE_CAUSE = 17;
	const ALCOVE_Z = 16;
	// the crates come and go (AjarLeftHanging.TendBelt): every helper looks for them afresh
	Array<AjarCrate> crates;
	void FindCrates()
	{
		crates.Clear();
		let it = ThinkerIterator.Create("AjarCrate");
		AjarCrate c;
		while (c = AjarCrate(it.Next())) crates.Push(c);
	}
	AjarLeftHanging LH() { return AjarLeftHanging(EventHandler.Find("AjarLeftHanging")); }
	string CratesSaid()
	{
		FindCrates();
		let lh = LH();
		string s = String.Format("%d crates (fed %d, taken away %d):", crates.Size(), lh ? lh.fed : -1, lh ? lh.cratesTaken : -1);
		for (int i = 0; i < crates.Size(); i++)
		{
			let c = crates[i];
			s = s .. String.Format(" (%.1f,%.1f,%.1f) %s v %.2f;", c.pos.x, c.pos.y - TimeOf(c) * OFF, c.pos.z, timeNames[TimeOf(c)], c.vel.xy.Length());
		}
		return s;
	}
	// none in the level (the feed's clock from 0)
	void CratesNone()
	{
		FindCrates();
		for (int i = 0; i < crates.Size(); i++) crates[i].Destroy();
		crates.Clear();
		let lh = LH();
		if (lh) lh.feedClock = 0;
	}
	// the three of the start, where they stood (map_lefthanging.CRATES)
	void CratesBack()
	{
		CratesNone();
		for (int i = 0; i < 3; i++)
		{
			Vector2 at = (1792, OFF + 584 + 40 * i);
			let c = Actor.Spawn("AjarCrate", (at, FloorAt(at)));
			if (c) c.angle = 90;
		}
		FindCrates();
	}
	bool CratesAtRest() { FindCrates(); for (int i = 0; i < crates.Size(); i++) if (crates[i].vel.xy.Length() > 0.01) return false; return true; }
	int CratesIn(int t, double x1, double y1, double x2, double y2) { FindCrates(); int n = 0; for (int i = 0; i < crates.Size(); i++) if (InBox(crates[i], t, x1, y1, x2, y2)) n++; return n; }
	// no crate left anywhere: every one in the level on the belt THEN (its strip from the stairs' foot to 123's portal),
	// three at most, and none at rest past the belt's end (over the grate or in the recess)
	bool CratesOnlyOnTheBelt()
	{
		FindCrates();
		if (crates.Size() > 3) return false;
		for (int i = 0; i < crates.Size(); i++)
		{
			let c = crates[i];
			if (!InBox(c, 1, 1760, 540, 1824, 800)) return false;
			if (c.pos.y - OFF > 724 && c.vel.xy.Length() < 0.05) return false;
		}
		return true;
	}
	double TierZ(int k) { return FZ(1088, 736 + 64 * (k - 1)); }
	bool SumpHeap(bool up) { for (int k = 1; k <= 5; k++) if (abs(TierZ(k) - (up ? BOTTOM + 24 * k : BOTTOM)) > 0.01) return false; return true; }
	bool CisternHeap(bool up) { return abs(FZ(1792, 744) - (up ? -96 : -120)) < 0.01 && abs(FZ(1792, 696) - (up ? -108 : -120)) < 0.01; }
	string HeapSaid()
	{
		return String.Format("belt %d, heap %d; the sump's tiers %.0f %.0f %.0f %.0f %.0f; the cistern's heap %.0f %.0f", Cause(BELT_RUN).setting, Cause(HEAP).setting,
			TierZ(1), TierZ(2), TierZ(3), TierZ(4), TierZ(5), FZ(1792, 696), FZ(1792, 744));
	}
	bool InAlcove(Actor a) { return InBox(a, 0, 944, 960, 1024, 1024); }
	bool InYardBOut(Actor a) { return InBox(a, 2, 1600, -704, 2624, 744); }       // yard B, out of 143's mouth
	void Heaped() { th.FollowFrames(); th.Snap(Cause(HEAP)); }
	int heapHealth, secretsBefore;
	Actor stoodOn;
	double headTop;
	double startX;
	// the lodger held at home, inside and asleep, until its own checks (it hunts the player, and the checks before
	// take him all over the level: it followed him into the sump and drowned when it was filled, or stood under him)
	bool lodgerFree;
	void HoldLodger()
	{
		if (lodgerFree) return;
		if (!lodger) { let it = ThinkerIterator.Create("AjarLodger"); lodger = AjarLodger(it.Next()); }
		if (!lodger || lodger.health <= 0 || lodger.bDormant) return;
		if (!lodger.inside || lodger.awake || lodger.hole) { lodger.GoInside(70); lodger.awake = false; lodger.vel = (0, 0, 0); lodger.SetOrigin(lodger.SpawnPoint, false); lodger.SetStateLabel("Spawn"); }
		lodger.wait = 35 * 60;
	}
	void Second(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		HoldLodger();
		if (At())
		{
			FindCrates();
			Check("beltStandingAtTheStart", Cause(BELT_RUN).setting == 0 && Cause(HEAP).setting == 0 && SumpHeap(false) && CisternHeap(false), HeapSaid());
			Check("threeCratesOnTheBeltThen", crates.Size() == 3 && CratesIn(1, 1760, 544, 1824, 720) == 3 && CratesAtRest(), CratesSaid());
		}
		// the lever: live THEN on the pump bay's west wall, dead NOW (in the cistern)
		if (At()) Use(mo, 1690, 640, 180);
		if (Seg(5) && tt == 4) Check("beltLeverDeadNow", Cause(BELT_RUN).setting == 0, HeapSaid());
		if (At()) Use(mo, 1690, OFF + 640, 180);
		// 1. run into the empty frame: the crates drop through the grate before 123 (no queue), one is fed onto the
		// belt's start after 100 tics; the heap NOW low in the cistern before 103
		if (Seg(120))
		{
			if (tt == 0) Check("beltLeverLiveThen", Cause(BELT_RUN).setting == 1, HeapSaid());
			if (tt == 119)
			{
				Check("runIntoTheEmptyFrameHeapInTheCistern", Cause(HEAP).setting == 1 && CisternHeap(true) && SumpHeap(false), HeapSaid());
				Check("cratesThroughTheGrateAtTheEmptyFrame", CratesIn(1, 1760, 724, 1824, 800) == 0 && LH().cratesTaken >= 3 && LH().fed >= 1 && CratesOnlyOnTheBelt(), CratesSaid());
			}
		}
		if (Seg(580) && tt == 579) Check("noCrateLeftAfter20sEmptyFrame", CratesOnlyOnTheBelt() && LH().fed >= 6, CratesSaid());
		// 2. stopped: no heap
		if (At()) Use(mo, 1690, OFF + 640, 180);
		if (Seg(80) && tt == 79) Check("standingNoHeap", Cause(BELT_RUN).setting == 0 && Cause(HEAP).setting == 0 && CisternHeap(false) && SumpHeap(false), HeapSaid());
		// 3. GREEN in 123 THEN, run: the crates go through GREEN to the store THEN (223) and are taken away there; the
		// heap NOW in the sump
		if (At()) { ScriptHang(green, 123); h.carried = null; Use(mo, 1690, OFF + 640, 180); }
		if (Seg(200) && tt == 199)
		{
			Check("runWithGreenIn123HeapInTheSump", Cause(HEAP).setting == 2 && SumpHeap(true) && CisternHeap(false), HeapSaid());
			Check("cratesThroughGreenTakenAway", CratesIn(1, 1024, 400, 1600, 1024) == 0 && CratesOnlyOnTheBelt(), CratesSaid());
		}
		// ... and the way through GREEN both ways with the belt running: the pump bay into the store, the store back
		// into the bay (out of 123's recess, the belt held under him)
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(40) && tt == 39) { Keys(); Check("intoTheStoreThroughGreenBeltRunning", InBox(mo, 1, 1024, 400, 1600, 1024), Where(mo) .. "; " .. CratesSaid()); }
		if (At()) Through(mo, 1184, OFF + 960, 90);
		if (Seg(40) && tt == 39) { Keys(); Check("backThrough223IntoThePumpBayBeltRunning", InBox(mo, 1, 1664, 384, 1920, 740), Where(mo) .. "; " .. CratesSaid()); }
		// ... and 20 seconds of it, the player off the belt
		if (At()) Pose(mo, 1690, OFF + 640, 180);
		if (Seg(700) && tt == 699) Check("noCrateLeftAfter20sGreen", CratesOnlyOnTheBelt() && Cause(BELT_RUN).setting == 1, CratesSaid());
		// 4. old GREEN in 123 (GREEN left BEFORE in 143): the heap stays in the sump
		if (At()) { ScriptHang(green, 143); h.carried = null; }
		if (Seg(70) && tt == 69) Check("oldGreenIn123HeapInTheSump", OldOf(123, 10, 223) && Cause(HEAP).setting == 2 && SumpHeap(true), HeapSaid() .. "; " .. Olds());
		// 5. another door in 123: none (the ten-year door, the clocked door, BLUE)
		if (At()) { ScriptHang(green, 141); ScriptHang(ten, 123); h.carried = null; }
		if (Seg(70) && tt == 69) Check("tenYearIn123NoHeap", Cause(HEAP).setting == 0 && SumpHeap(false) && CisternHeap(false), HeapSaid());
		if (At()) { ScriptHang(ten, 122); ScriptHang(clocked, 123); h.carried = null; Heaped(); }
		if (At()) Check("clockedIn123NoHeap", Cause(HEAP).setting == 0, HeapSaid());
		// (20 seconds of the belt into the clocked door: its crates go to 103 NOW, the cistern, and are taken away there)
		if (Seg(700) && tt == 699) Check("noCrateLeftAfter20sClocked", CratesOnlyOnTheBelt() && clocked.frame == F(123) && Cause(BELT_RUN).setting == 1, CratesSaid());
		if (At()) { PutBack(clocked); ScriptHang(blue, 123); h.carried = null; Heaped(); }
		if (At()) Check("blueIn123NoHeap", Cause(HEAP).setting == 0, HeapSaid());
		// 6. the ten-year door in 123 (the way to yard B) with the belt running: the crates ride through it to yard B
		// BEFORE and are taken away there; the player gets through 143 both ways, back at a walk and at a run
		if (At()) { PutBack(blue); ScriptHang(ten, 123); h.carried = null; CratesBack(); }
		if (Seg(200) && tt == 199) { Info("the ten-year door in 123, the belt running: " .. CratesSaid()); Check("cratesThroughTheTenYearDoorTakenAway", CratesIn(2, 1600, -704, 2624, 800) == 0 && CratesOnlyOnTheBelt(), CratesSaid()); }
		if (Seg(500) && tt == 499) Check("noCrateLeftAfter20sTenYear", CratesOnlyOnTheBelt() && ten.frame == F(123) && Cause(BELT_RUN).setting == 1, CratesSaid());
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(60) && tt == 59) { Keys(); Check("throughTheTenYearDoorIntoYardBBeltRunning", InYardBOut(mo), Where(mo) .. "; " .. CratesSaid()); }
		// back from yard B through 143 into 123's recess THEN, the belt running: held under him, not pushed back
		if (At()) Through(mo, 1792, 2 * OFF + 708, 90);
		if (Seg(60) && tt == 59) { Keys(); Check("backThrough143BeltRunningAtAWalk", TimeOf(mo) == 1 && mo.pos.y - OFF < 740 && mo.pos.x > 1664 && mo.pos.x < 1920, Where(mo) .. "; " .. CratesSaid()); }
		if (At()) Through(mo, 1792, OFF + 708, 90);
		if (Seg(60) && tt == 59) { Keys(); Info("into yard B again: " .. Where(mo)); Pose(mo, 1792, 2 * OFF + 708, 90); Keys(RUNKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("backThrough143BeltRunningAtARun", TimeOf(mo) == 1 && mo.pos.y - OFF < 740 && mo.pos.x > 1664 && mo.pos.x < 1920, Where(mo) .. "; " .. CratesSaid()); }
		// ... and with the belt stopped afterwards
		if (At()) Use(mo, 1690, OFF + 640, 180);
		if (Seg(30) && tt == 29) { Info("the belt stopped: " .. CratesSaid()); Through(mo, 1792, OFF + 708, 90); }
		if (Seg(60) && tt == 59) { Keys(); Check("throughTheTenYearDoorBeltStopped", InYardBOut(mo), Where(mo) .. "; " .. CratesSaid()); }
		// 7. the belt run into the empty frame (the crates through the grate, none queued), then the ten-year door hung
		// by USE from in front of the frame (on the grate), and through it
		if (At()) { ScriptHang(ten, 122); h.carried = null; CratesBack(); Set(BELT_RUN, 1); Pose(mo, 1690, OFF + 640, 180); }
		if (Seg(150) && tt == 149) { Check("noQueueAtTheEmptyFrame", CratesIn(1, 1760, 724, 1824, 800) == 0 && CratesOnlyOnTheBelt(), CratesSaid()); InHand(ten); Use(mo, 1792, OFF + 740, 90); }
		if (Seg(5) && tt == 4) { Check("tenYearHungFromInFrontAfterTheEmptyFrame", ten.frame == F(123), DoorsSaid()); Through(mo, 1792, OFF + 708, 90); }
		if (Seg(60) && tt == 59) { Keys(); Check("throughTheTenYearDoorAfterTheEmptyFrame", InYardBOut(mo), Where(mo) .. "; " .. CratesSaid()); }
		// 7b. walking to 123 along the running belt (on it, from its start): held under him, so not carried
		if (At()) { ScriptHang(ten, 122); h.carried = null; CratesNone(); Set(BELT_RUN, 1); Pose(mo, 1792, OFF + 560, 90); WalkTo(1792, OFF + 744); }
		if (Seg(70) && tt == 69) { Check("walkedTo123AlongTheRunningBelt", InBox(mo, 1, 1776, 728, 1808, 768) && LH().beltHeld && Cause(BELT_RUN).setting == 1, Where(mo)); startX = mo.pos.y; }
		if (Seg(35) && tt == 34) Check("notCarriedStandingBefore123", abs(mo.pos.y - startX) < 0.5 && LH().beltHeld && !F(123).door, Where(mo));
		if (At()) Pose(mo, 1690, OFF + 640, 180);
		if (Seg(5) && tt == 4) Check("beltRunsAgainOnceHeIsOff", !LH().beltHeld && Cause(BELT_RUN).setting == 1 && Cause(HEAP).setting == 1, HeapSaid());
		// 8. the climb to the alcove, dry: GREEN in 123, the belt running, the heap in the sump
		if (At()) { ScriptHang(ten, 122); ScriptHang(green, 123); h.carried = null; Set(BELT_RUN, 1); Heaped(); CratesBack(); secretsBefore = level.found_secrets; }
		if (At()) { Pose(mo, 1056, 690, 90); WalkTo(1088, 990); }
		if (Seg(120) && tt == 119) { walking = false; Keys(); Check("upTheHeapDry", abs(mo.pos.z - (BOTTOM + 120)) < 1 && InSump(mo), Where(mo) .. "; " .. HeapSaid()); heapHealth = mo.health; WalkTo(970, 992); }
		if (Seg(60) && tt == 59)
		{
			walking = false; Keys();
			Check("intoTheAlcoveDry", InAlcove(mo) && abs(mo.pos.z - ALCOVE_Z) < 1, Where(mo));
			Check("theSoulSphereAndTheRockets", mo.health > heapHealth && mo.CountInv("RocketAmmo") >= 5, String.Format("health %d (was %d), rockets %d", mo.health, heapHealth, mo.CountInv("RocketAmmo")));
			Check("theAlcoveIsASecret", level.found_secrets == secretsBefore + 1, String.Format("secrets %d (was %d)", level.found_secrets, secretsBefore));
		}
		if (Seg(200) && tt == 199) Check("aCacodemonAtTheAlcove", Cause(ALCOVE).setting == 1 && ToCome(63, ALCOVE * 16 + 1) == 0, String.Format("%d to come", ToCome(63, ALCOVE * 16 + 1)));
		// 9. key 2 from no tier, dry: at a run and running and strafing at once, with the jump key held, from each tier's
		// east edge at the ledge (each at the speed a long run reaches: the tiers are too short to come up to speed on)
		if (At()) { Pose(mo, 700, 200, 0); Keys(RUNKEY); }
		if (Seg(60) && tt == 59) { runV = mo.vel.xy.Length(); Keys(); }
		if (At()) { Pose(mo, 700, 200, VectorAngle(RUNKEY, SIDERUNKEY)); Keys(RUNKEY, 0, SIDERUNKEY); }
		if (Seg(60) && tt == 59) { diagV = mo.vel.xy.Length(); Keys(); Info(String.Format("flat out: running %.2f a tic, running and strafing %.2f", runV, diagV)); }
		for (int k = 1; k <= 5; k++)
		{
			double y = 736 + 64 * (k - 1), ty = clamp(y, 880, 1000);
			double d = VectorAngle(1460 - 1140, ty - y);
			if (At()) { Pose(mo, 1140, y, d, 0, BOTTOM + 24 * k); mo.vel = (Actor.AngleToVector(d, runV), 0); Keys(RUNKEY, BT_JUMP); }
			if (Seg(70) && tt == 69) { Keys(); Check(String.Format("noKey2RunningFromTier%d", k), !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
			if (At()) { Pose(mo, 1140, y, d + VectorAngle(RUNKEY, SIDERUNKEY), 0, BOTTOM + 24 * k); mo.vel = (Actor.AngleToVector(d, diagV), 0); Keys(RUNKEY, BT_JUMP, SIDERUNKEY); }
			if (Seg(70) && tt == 69) { Keys(); Check(String.Format("noKey2RunningAndStrafingFromTier%d", k), !Has(mo, 2) && mo.pos.z < BOTTOM + 1, Where(mo)); }
		}
		// ... nor from a monster's head at the ledge's foot (the lodger, 60 high, and a hell knight, 64, Doom's tallest
		// that walks here; each held still), the player on it at a run with the jump held, straight and strafing
		for (int k = 0; k < 4; k++)
		{
			if (At())
			{
				Actor under;
				if (k < 2) { under = lodger; lodger.inside = false; lodger.alpha = 0.6; under.bInvisible = false; under.bSolid = true; under.bShootable = true; under.SetStateLabel("Prowl"); }
				else under = Actor.Spawn("HellKnight", (1420, 992, BOTTOM));
				kept.Push(under);
				under.SetOrigin((1439 - under.radius, 992, BOTTOM), false);
				under.vel = (0, 0, 0);
				under.Deactivate(null);
				stoodOn = under;
				Pose(mo, under.pos.x, 992, k & 1 ? VectorAngle(RUNKEY, SIDERUNKEY) : 0, 0, BOTTOM + under.height);
				headTop = mo.pos.z;
				Keys(RUNKEY, BT_JUMP, k & 1 ? SIDERUNKEY : 0);
			}
			if (Seg(70)) headTop = max(headTop, mo.pos.z);
			if (tt == 69 && tic == cur - 1)
			{
				Keys();
				Info(String.Format("on its head at %.0f, the jump's top %.1f (the ledge %d)", BOTTOM + stoodOn.height, headTop, BOTTOM + 112));
				Check(String.Format("noKey2From%sHead%s", k < 2 ? "TheLodgers" : "AHellKnights", k & 1 ? "Strafing" : ""), !Has(mo, 2) && mo.pos.z < BOTTOM + 112 - 1,
					Where(mo) .. String.Format("; under him %s, %.0f high, at (%.1f,%.1f,%.1f)", stoodOn.GetClassName(), stoodOn.height, stoodOn.pos.x, stoodOn.pos.y, stoodOn.pos.z));
				kept.Clear();
				if (k < 2) { stoodOn.Activate(null); lodger.GoInside(70); lodger.awake = false; lodger.SetOrigin(lodger.SpawnPoint, false); lodger.SetStateLabel("Spawn"); }
				else { stoodOn.ClearCounters(); stoodOn.Destroy(); }
				Pose(mo, 1300, 800, 0);
			}
		}
		// 10. the heap rising under the player and going from under him (dry): he rides it up, not crushed nor shut in;
		// he falls with it; in the alcove when it goes, he stays and drops out
		if (At()) { Set(BELT_RUN, 0); Heaped(); Pose(mo, 1088, 864, 0); heapHealth = mo.health; }
		if (At()) Set(BELT_RUN, 1);
		if (Seg(90) && tt == 89) { Check("theHeapRisesUnderThePlayer", abs(mo.pos.z - (BOTTOM + 72)) < 1 && abs(TierZ(3) - (BOTTOM + 72)) < 0.01 && mo.health == heapHealth, Where(mo) .. "; " .. HeapSaid()); WalkTo(1300, 864); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("offTheRisenHeap", abs(mo.pos.z - BOTTOM) < 1 && mo.pos.x > 1250, Where(mo)); }
		if (At()) { Pose(mo, 1088, 992, 0); Set(BELT_RUN, 0); }
		if (Seg(90) && tt == 89) Check("theHeapGoesFromUnderThePlayer", abs(mo.pos.z - BOTTOM) < 1 && SumpHeap(false), Where(mo) .. "; " .. HeapSaid());
		if (At()) { Set(BELT_RUN, 1); Heaped(); Pose(mo, 970, 992, 0); Set(BELT_RUN, 0); }
		if (Seg(90) && tt == 89) { Check("inTheAlcoveWhenTheHeapGoes", InAlcove(mo) && abs(mo.pos.z - ALCOVE_Z) < 1 && SumpHeap(false), Where(mo)); WalkTo(1100, 992); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("dropsOutOfTheAlcove", abs(mo.pos.z - BOTTOM) < 1 && mo.pos.x > 1050, Where(mo)); }
		// ... in the cistern NOW before 103: the low heap rising under him (GREEN out of 123, the belt running)
		if (At()) { Pose(mo, 1792, 744, 90); Set(BELT_RUN, 1); ScriptUnhang(green); PutBack(green); }
		if (Seg(90) && tt == 89) Check("theCisternsHeapRisesUnderThePlayer", Cause(HEAP).setting == 1 && abs(mo.pos.z + 96) < 1, Where(mo) .. "; " .. HeapSaid());
		// 11. the sump full (the valve open, GREEN in 123 THEN: old GREEN in 103): the climb out of the water onto the
		// heap and into the alcove; without the heap the alcove is not reached by swimming
		if (At()) { Set(VALVE, 1); ScriptHang(green, 123); h.carried = null; Heaped(); sump.w = BOTTOM + 96; }
		if (Seg(70) && tt == 69) Info("full: " .. Water() .. "; " .. HeapSaid());
		if (At()) { sump.w = BOTTOM + 96; Pose(mo, 1230, 928, 180, 0, sump.w - 30); Keys(WALKKEY, BT_JUMP); startX = mo.pos.x; }
		if (Seg(120) && tt == 119) { Keys(); Check("outOfTheWaterOntoTheHeap", mo.pos.x < 1152 && mo.pos.z >= BOTTOM + 96 - 0.5 && mo.pos.z > -40, Where(mo) .. "; " .. Water()); WalkTo(1088, 992); }
		if (Seg(50) && tt == 49) WalkTo(970, 992);
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("intoTheAlcoveFull", InAlcove(mo) && abs(mo.pos.z - ALCOVE_Z) < 1, Where(mo) .. "; " .. Water()); }
		if (At()) { Set(BELT_RUN, 0); Heaped(); sump.w = BOTTOM + 96; }
		for (int j = 0; j < 2; j++)
		{
			if (At()) { sump.w = BOTTOM + 96; Pose(mo, 1060, j ? 968 : 1000, 180, 0, sump.w - 30); Keys(WALKKEY, BT_JUMP); }
			if (Seg(150) && tt == 149) { Keys(); Check(String.Format("theAlcoveNotBySwimming%d", j + 1), !InAlcove(mo) && mo.pos.z < ALCOVE_Z - 1 && SumpHeap(false), Where(mo) .. "; " .. Water()); }
		}
		if (At()) { Set(VALVE, 0); sump.w = BOTTOM; ScriptUnhang(green); PutBack(green); Set(BELT_RUN, 0); Heaped(); }
		Fitters(mo);
		LodgerChecks(mo);
		if (At()) Done();
	}

	// --- the fitters' room and the string line (THEN and NOW; BEFORE the strings on yard A's ground, moved by hand:
	// 2026-12-05, until then a lever on a post, dead plates on the room's south wall THEN and NOW) ---------------------
	double PartA() { return CZ(680, -176); }
	double PartB() { return CZ(856, -176); }
	string LineSaid() { return String.Format("line %d; partition A %.0f, B %.0f (NOW), THEN %.0f, %.0f; strings A %s, B %s", Cause(LINE_CAUSE).setting,
		PartA(), PartB(), CZ(680, OFF - 176), CZ(856, OFF - 176), TexMan.GetName(level.PointInSector((680, 2 * OFF - 100)).GetTexture(Sector.floor)),
		TexMan.GetName(level.PointInSector((856, 2 * OFF - 100)).GetTexture(Sector.floor))); }
	bool AtA() { return Cause(LINE_CAUSE).setting == 0 && PartA() == 0 && PartB() == 128 && CZ(680, OFF - 176) == 0 && CZ(856, OFF - 176) == 128; }
	bool AtB() { return Cause(LINE_CAUSE).setting == 1 && PartA() == 128 && PartB() == 0 && CZ(680, OFF - 176) == 128 && CZ(856, OFF - 176) == 0; }
	bool Strung(bool a)
	{
		string sa = TexMan.GetName(level.PointInSector((680, 2 * OFF - 100)).GetTexture(Sector.floor));
		string sb = TexMan.GetName(level.PointInSector((856, 2 * OFF - 100)).GetTexture(Sector.floor));
		return (sa ~== "AJLHSTR") == a && (sb ~== "AJLHSTR") == !a;
	}
	int secretsAt;
	// the room's south wall at time t (y -320) by the middle (688..848), where the lever's dead plates were: plain, the
	// same wall as the west strip's, no special on it
	bool SouthWallPlain(int t)
	{
		string wall = "", plain = "";
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y != t * OFF - 320 || l.v2.p.y != t * OFF - 320) continue;
			double x1 = min(l.v1.p.x, l.v2.p.x), x2 = max(l.v1.p.x, l.v2.p.x);
			string tex = l.sidedef[0] ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "-";
			if (x1 >= 512 && x2 <= 672) plain = tex;
			if (x1 >= 688 && x2 <= 848) { if (l.special || (wall != "" && wall != tex)) return false; wall = tex; n++; }
		}
		return n > 0 && wall != "" && wall == plain;
	}
	string SouthWall(int t)
	{
		string s = "";
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y == t * OFF - 320 && l.v2.p.y == t * OFF - 320)
				s = s .. String.Format(" %.0f..%.0f %s special %d;", l.v1.p.x, l.v2.p.x, l.sidedef[0] ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "-", l.special);
		}
		return s;
	}
	void Fitters(Actor mo)
	{
		if (At()) Check("lineAtAAtTheStart", AtA() && Strung(true), LineSaid());
		// through the doorway from the hall (NOW): the middle, the east strip (a berserk pack); the west strip shut
		if (At()) { Pose(mo, 768, 120, 270); WalkTo(768, -176); }
		if (Seg(70) && tt == 69) { walking = false; Keys(); Check("throughTheDoorwayIntoTheFittersRoom", InBox(mo, 0, 688, -320, 848, -32), Where(mo)); WalkTo(944, -176); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("theEastStripAtA", InBox(mo, 0, 864, -320, 1024, -32) && mo.CountInv("PowerStrength") > 0, Where(mo)); WalkTo(592, -176); }
		if (Seg(120) && tt == 119) { walking = false; Keys(); Check("theWestStripShutAtA", mo.pos.x > 688 + 15, Where(mo)); }
		// THEN the same
		if (At()) { Pose(mo, 768, OFF + 120, 270); WalkTo(768, OFF - 176); }
		if (Seg(70) && tt == 69) { walking = false; Keys(); Check("throughTheDoorwayThen", InBox(mo, 1, 688, -320, 848, -32), Where(mo)); WalkTo(944, OFF - 176); }
		if (Seg(60) && tt == 59) { walking = false; Keys(); Check("theEastStripAtAThen", InBox(mo, 1, 864, -320, 1024, -32), Where(mo)); WalkTo(592, OFF - 176); }
		if (Seg(120) && tt == 119) { walking = false; Keys(); Check("theWestStripShutAtAThen", mo.pos.x > 688 + 15, Where(mo)); }
		// the room's south wall THEN and NOW where the lever's dead plates were: the plain wall, nothing to use there
		if (At()) Use(mo, 768, -300, 270);
		if (Seg(70) && tt == 69) Check("southWallPlainNow", AtA() && SouthWallPlain(0), LineSaid() .. ";" .. SouthWall(0));
		if (At()) Use(mo, 768, OFF - 300, 270);
		if (Seg(70) && tt == 69) Check("southWallPlainThen", AtA() && SouthWallPlain(1), LineSaid() .. ";" .. SouthWall(1));
		// BEFORE: no post; the string moved by hand, USE on it (both rows, and the pegs), both ways, each move said
		if (At()) Use(mo, 712, 2 * OFF - 240, 180);                     // the strung row A, from the east
		if (Seg(5) && tt == 4) Check("stringMovedSaid", Said("You move the builders' string") && Said("to the other row of pegs."), h.said);
		if (Seg(160) && tt == 159) Check("stringMovedByHandToB", AtB() && Strung(false), LineSaid());     // (B down over 64 tics, then A up: one hole at a time)
		if (At()) Use(mo, 824, 2 * OFF - 100, 0);                       // the strung row B, from the west
		if (Seg(5) && tt == 4) Check("stringMovedBackSaid", Said("You move the builders' string"), h.said);
		if (Seg(160) && tt == 159) Check("stringMovedByHandBackToA", AtA() && Strung(true), LineSaid());
		if (At()) Use(mo, 888, 2 * OFF - 250, 180);                     // the bare row B, from the east
		if (Seg(160) && tt == 159) Check("bareRowUsedMovesTheStringToB", AtB() && Strung(false), LineSaid());
		if (At()) Use(mo, 712, 2 * OFF - 176, 180);                     // row A's middle peg, from the east
		if (Seg(160) && tt == 159) Check("pegUsedMovesTheStringToA", AtA() && Strung(true), LineSaid());
		if (At()) Use(mo, 650, 2 * OFF - 100, 0);                       // the strung row A, from the west
		if (Seg(160) && tt == 159) Check("fromTheWestToB", AtB() && Strung(false), LineSaid());
		// at B: the west strip open (NOW the fourth secret: blue armour, a backpack), the east one shut
		if (At()) { Pose(mo, 768, -176, 180); WalkTo(592, -240); secretsAt = level.found_secrets; }
		if (Seg(70) && tt == 69) WalkTo(592, -112);
		if (Seg(50) && tt == 49)
		{
			walking = false; Keys();
			Check("theWestStripAtB", InBox(mo, 0, 512, -320, 672, -32), Where(mo));
			Check("theWestStripsArmourAndBackpack", mo.CountInv("BlueArmor") + mo.CountInv("BasicArmor") > 0 && mo.CountInv("Backpack") > 0,
				String.Format("armour %d, backpack %d", mo.CountInv("BasicArmor"), mo.CountInv("Backpack")));
			Check("theWestStripIsASecret", level.found_secrets == secretsAt + 1, String.Format("secrets %d (was %d)", level.found_secrets, secretsAt));
			WalkTo(944, -176);
		}
		if (Seg(120) && tt == 119) { walking = false; Keys(); Check("theEastStripShutAtB", mo.pos.x < 848 - 15, Where(mo)); }
		if (At()) { Pose(mo, 768, OFF - 176, 180); WalkTo(592, OFF - 176); }
		if (Seg(70) && tt == 69) { walking = false; Keys(); Check("theWestStripAtBThen", InBox(mo, 1, 512, -320, 672, -32), Where(mo)); }
		// the partition waits for the player standing on its line (hold): the line back to A by its lever BEFORE, the
		// player NOW on A's place; A goes up once he steps off
		if (At()) Pose(mo, 680, -176, 0);
		if (At()) { Info("on A's line NOW: " .. Where(mo)); let c = Cause(LINE_CAUSE); th.SetCause(c, 0, null); heapHealth = mo.health; }
		if (Seg(100) && tt == 99) { Check("partitionAWaitsForThePlayer", PartA() == 128 && mo.health == heapHealth && Cause(LINE_CAUSE).setting == 0 && PartB() == 0, LineSaid() .. "; " .. Where(mo)); WalkTo(768, -176); }
		if (Seg(220) && tt == 219) { walking = false; Keys(); Check("partitionABuiltOnceHeIsOff", AtA() && Strung(true) && mo.pos.x > 688 + 15, LineSaid() .. "; " .. Where(mo)); }
	}

	// --- the lodger (bay C's 102; 105 the only other frame it may use; gone while an old door hangs NOW in 102) -------
	AjarLodger lodger;
	int wrongHole, outAt, seenOut, at105, at102;
	bool OldIn102() { let f = F(102); return f && f.door && f.door.IsOld(); }
	string Lodged() { return lodger ? String.Format("lodger: inside %d, awake %d, hole %d, wait %d, at %s, health %d", lodger.inside, lodger.awake, lodger.hole ? lodger.hole.args[0] : 0, lodger.wait, Where(lodger), lodger.health) : "no lodger"; }
	bool Home() { return lodger.inside && !lodger.awake && (lodger.pos.xy - lodger.SpawnPoint.xy).Length() < 1 && lodger.bInvisible; }
	// a lodger's check: while it lives; dead (before the killing check), one check says so and the rest are not made
	bool lodgerDeadSaid;
	bool LDead() { return !lodger || lodger.health <= 0; }
	void LCheck(string what, bool ok, string info = "")
	{
		if (LDead()) { if (!lodgerDeadSaid) { lodgerDeadSaid = true; Check("theLodgerLivesForItsChecks", false, "before " .. what .. ": " .. Lodged()); } return; }
		Check(what, ok, info);
	}
	void LodgerChecks(Actor mo)
	{
		if (lodger && lodger.hole && lodger.hole.args[0] != 102 && lodger.hole.args[0] != 105) wrongHole++;
		if (lodger && !lodger.inside && TimeOf(lodger) != AjarThen.T_NOW) wrongHole++;
		if (At())
		{
			let it = ThinkerIterator.Create("AjarLodger");
			lodger = AjarLodger(it.Next());
			LCheck("oneLodger102And105", lodger && lodger.args[0] == 320 && lodger.args[1] == 102 && lodger.args[2] == 105 && !lodger.args[3] && TimeOf(lodger) == AjarThen.T_NOW, Lodged());
			// (the tests before took the player near bay C: sent home asleep, as the level does when an old door goes)
			lodgerFree = true;
			if (!LDead()) { lodger.GoInside(70); lodger.awake = false; lodger.SetOrigin(lodger.SpawnPoint, false); lodger.SetStateLabel("Spawn"); }
			Pose(mo, 320, 96, 90);
		}
		if (!lodger) return;
		if (Seg(140) && tt == 139) LCheck("asleepWhileThePlayerIsAway", lodger.inside && !lodger.awake, Lodged());
		// in bay C: it wakes, and comes out of 102 or 105
		if (At()) { Pose(mo, 832, 400, 90); outAt = -1; }
		if (Seg(600))
		{
			if (outAt < 0 && !lodger.inside) { outAt = tt; Info("out at t+" .. tt .. ": " .. Lodged()); }
			if (tt == 599) LCheck("wakesInBayCAndComesOut", lodger.awake && outAt >= 0, Lodged());
		}
		// the clocked door hung in 105 (the way's first action) plugs it there: it knocks at 102 only (the player in the
		// hall's west end, both frames in sight; it is put back in and woken each time it is out, to knock again)
		if (At()) { ScriptHang(clocked, 105); h.carried = null; at105 = 0; at102 = 0; Pose(mo, 700, 200, 90); }
		if (Seg(1400))
		{
			if (!LDead() && !lodger.inside && lodger.InStateSequence(lodger.CurState, lodger.FindState("Prowl"))) { lodger.GoInside(10); lodger.awake = true; lodger.SetStateLabel("Spawn"); }
			bool knocking = lodger.inside && lodger.hole && lodger.InStateSequence(lodger.CurState, lodger.FindState("Knock"));
			if (knocking && lodger.hole.args[0] == 105) at105++;
			if (knocking && lodger.hole.args[0] == 102) at102++;
			if (tt == 1399) LCheck("pluggedAt105ByTheClockedDoor", at105 == 0 && at102 > 0 && clocked.frame == F(105), String.Format("tics knocking at 105 %d, at 102 %d; ", at105, at102) .. Lodged());
		}
		if (At()) PutBack(clocked);
		// an old door NOW in 102 (GREEN left THEN in 122): gone at once, and stays gone
		if (At()) { ScriptHang(green, 122); h.carried = null; }
		if (At()) LCheck("goneAtOnceWithAnOldDoorIn102", OldIn102() && lodger.inside && lodger.bInvisible && !lodger.bSolid, Lodged() .. "; " .. DoorsSaid());
		if (At()) seenOut = 0;
		if (Seg(500)) { if (!lodger.inside || lodger.hole) seenOut++; if (tt == 499) LCheck("goneWhileTheOldDoorHangs", seenOut == 0 && OldIn102(), String.Format("seen out or knocking %d tics; ", seenOut) .. Lodged()); }
		// ... GREEN left BEFORE in 142 (old GREEN in 122 and 102): the same
		if (At()) { ScriptHang(green, 142); h.carried = null; }
		if (Seg(200)) { if (!lodger.inside || lodger.hole) seenOut++; if (tt == 199) LCheck("goneWithOldGreenFrom142", seenOut == 0 && OldIn102(), String.Format("seen out or knocking %d tics; ", seenOut) .. Lodged()); }
		// the old door goes: back in 102, asleep; it wakes again as the player is near and comes out
		if (At()) { ScriptUnhang(green); PutBack(green); }
		if (At()) LCheck("backIn102AsleepWhenTheDoorGoes", !OldIn102() && Home(), Lodged());
		if (At()) { Pose(mo, 320, 96, 90); }
		if (Seg(200) && tt == 199) LCheck("asleepAgainWhileThePlayerIsAway", Home(), Lodged());
		if (At()) { Pose(mo, 832, 400, 90); outAt = -1; }
		if (Seg(600))
		{
			if (outAt < 0 && !lodger.inside) { outAt = tt; Info("out again at t+" .. tt .. ": " .. Lodged()); }
			if (tt == 599) LCheck("wakesAgainAndComesOut", outAt >= 0, Lodged());
		}
		if (At()) LCheck("onlyFrames102And105NowAllAlong", wrongHole == 0, String.Format("%d tics at another frame or time", wrongHole));
		// never at another time: put out THEN by script, it is home at once
		if (At() && !LDead()) { if (lodger.inside) { lodger.inside = false; lodger.bInvisible = false; lodger.SetStateLabel("Prowl"); } lodger.SetOrigin((832, OFF + 300, 0), false); }
		if (At()) LCheck("sentHomeFromAnotherTime", lodger.inside && Home(), Lodged());
		// killed is killed: shot dead out in bay C it stays dead where it fell, when an old door is hung in 102 and
		// when it goes again (AjarLodger.TimesLaw leaves a dead lodger be: it never comes back)
		if (At() && !LDead())
		{
			Pose(mo, 832, 300, 90);
			lodger.inside = false; lodger.awake = true; lodger.bInvisible = false; lodger.bSolid = true; lodger.bShootable = true; lodger.alpha = 0.6;
			lodger.SetOrigin((832, 420, 0), false);
			lodger.SetStateLabel("Prowl");
			lodger.DamageMobj(mo, mo, lodger.health, 'Hitscan', DMG_FORCED);
		}
		if (Seg(70) && tt == 69)
		{
			killedAt = lodger.pos;
			Check("theLodgerShotDead", lodger.health <= 0 && lodger.InStateSequence(lodger.CurState, lodger.FindState("Death")), Lodged());
			ScriptHang(green, 122); h.carried = null;
		}
		if (Seg(70) && tt == 69) { Info("old GREEN in 102 over the dead lodger: " .. Lodged()); ScriptUnhang(green); PutBack(green); }
		if (Seg(140) && tt == 139)
			Check("killedIsKilledWhenTheOldDoorGoes", lodger.health <= 0 && !lodger.inside && !lodger.bInvisible && (lodger.pos - killedAt).Length() < 1
				&& lodger.InStateSequence(lodger.CurState, lodger.FindState("Death")) && !OldIn102(), Lodged());
	}
	Vector3 killedAt;

	// === MODE=7: views of the second version for a person to judge (smoke_MAP24_7.cfg: a shot at 70 n) ==============
	void View2(Actor mo, string what, double x, double y, double ang, double pitch = 0) { View(mo, what, x, y, ang, pitch); }
	void Views2(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; mo.player.cheats |= CF_NOTARGET; FindCrates(); let it = ThinkerIterator.Create("AjarLodger"); lodger = AjarLodger(it.Next()); }
		// 1. the belt THEN
		if (At()) View2(mo, "the pump bay THEN from its stairs: the belt standing, three crates on it, 123 at its end", 1712, OFF + 430, 72);
		if (Seg(69)) {}
		if (At()) View2(mo, "the pump bay THEN: the belt's lever on the west wall", 1740, OFF + 640, 180);
		if (Seg(69)) {}
		if (At()) View2(mo, "the belt THEN close: the crates, the curbs, the grate before 123", 1700, OFF + 700, 30, 10);
		if (Seg(69)) {}
		if (At()) Set(BELT_RUN, 1);
		if (Seg(139)) {}
		if (At()) View2(mo, "the belt THEN running into the empty 123: the crates gone through the grate, none queued at the frame", 1712, OFF + 560, 68);
		if (Seg(69)) {}
		if (At()) View2(mo, "the cistern NOW (dry), the belt run into the empty 123: the low heap before 103 (12 and 24)", 1792, 520, 90, 10);
		if (Seg(69)) {}
		if (At()) View2(mo, "the low heap before 103 NOW close", 1740, 640, 60, 15);
		if (Seg(69)) {}
		if (At()) { ScriptHang(green, 123); h.carried = null; CratesBack(); }
		if (Seg(209)) {}
		if (At()) View2(mo, "the pump bay THEN, GREEN in 123, the belt running: the crates gone through", 1712, OFF + 560, 68);
		if (Seg(69)) {}
		if (At()) View2(mo, "the store THEN at GREEN's far side 223: no crate left there (each taken away past the portal)", 1184, OFF + 760, 90);
		if (Seg(69)) {}
		// 2. the heap in the sump NOW, the alcove
		if (At()) View2(mo, "the sump NOW from its bottom: the heap, five tiers in the north-west corner; the alcove over it", 1360, 760, 150);
		if (Seg(69)) {}
		if (At()) View2(mo, "the sump NOW from the landing: the heap and the alcove (an opening high in the west wall, its lamp lit)", 1450, 420, 124);
		if (Seg(69)) {}
		if (At()) View2(mo, "the sump NOW from the stair's foot: the heap's tiers rising north, 203's mouth clear right", 1056, 690, 80);
		if (Seg(69)) {}
		if (At()) View2(mo, "the heap's top tier NOW: the alcove's opening, west", 1120, 992, 180);
		if (Seg(69)) {}
		if (At()) View2(mo, "in the alcove NOW: the soul sphere and the rockets, the sump beyond", 952, 992, 0);
		if (Seg(69)) {}
		if (At()) View2(mo, "from the top tier NOW toward the ledge with key 2 (the gap)", 1120, 992, 0);
		if (Seg(69)) {}
		if (At()) { Set(VALVE, 1); if (sump) sump.w = BOTTOM + 96; View2(mo, "the sump NOW full: the heap's top tiers over the water, the alcove", 1250, 900, 165); }
		if (Seg(69)) {}
		if (At()) { if (sump) sump.w = BOTTOM + 96; View2(mo, "the sump NOW full, from the landing", 1450, 420, 124); }
		if (Seg(69)) {}
		if (At()) { Set(VALVE, 0); if (sump) sump.w = BOTTOM; Set(BELT_RUN, 0); Heaped(); View2(mo, "the sump NOW, the belt stopped: no heap; the alcove out of reach", 1360, 760, 150); }
		if (Seg(69)) {}
		// 3. the fitters' room and the string line
		if (At()) { ScriptUnhang(green); PutBack(green); View2(mo, "the hall NOW: the doorway into the fitters' room in its south wall", 768, 200, 270); }
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room NOW, the line at A: the middle, partition A built (west)", 800, -176, 180);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room NOW, the line at A: the east strip open (a berserk pack)", 736, -176, 0);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room NOW: its south wall plain (no dead plate since 2026-12-05)", 768, -250, 270);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room THEN, the line at A: partition A (west)", 800, OFF - 176, 180);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room THEN: the east strip (a medikit, shells)", 736, OFF - 176, 0);
		if (Seg(69)) {}
		if (At()) View2(mo, "yard A BEFORE: the two string lines on the ground, A strung; no post (moved by hand)", 768, 2 * OFF + 40, 270, 20);
		if (Seg(69)) {}
		if (At()) View2(mo, "yard A BEFORE: the strung row A close, its pegs (USE on it moves it)", 740, 2 * OFF - 120, 225, 30);
		if (Seg(69)) {}
		if (At()) Use(mo, 712, 2 * OFF - 240, 180);              // moved by hand
		if (Seg(69)) {}
		if (At()) View2(mo, "yard A BEFORE, the line moved to B: the string on B", 768, 2 * OFF + 40, 270, 20);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room NOW, the line at B: the west strip open (blue armour, a backpack: the fourth secret)", 800, -176, 180);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room NOW, the line at B: partition B built (east)", 736, -176, 0);
		if (Seg(69)) {}
		if (At()) View2(mo, "the fitters' room THEN, the line at B: the west strip (bullets, a stimpack)", 800, OFF - 176, 180);
		if (Seg(69)) {}
		// 4. bay C: the notice THEN, the lodger NOW
		if (At()) { Set(LINE_CAUSE, 0); View2(mo, "bay C THEN: the rig, the ten-year door in 122, the second notice right of it", 832, OFF + 420, 80); }
		if (Seg(69)) {}
		if (At()) View2(mo, "bay C THEN: FRAMES OFF TEST ARE TO BE KEPT HUNG. AN EMPTY FRAME DOES NOT STAY EMPTY.", 912, OFF + 420, 90, -14);
		if (Seg(69)) {}
		if (At()) View2(mo, "bay C NOW: frame 102 empty (the lodger's home)", 832, 420, 90);
		if (Seg(69)) {}
		if (At()) { View2(mo, "bay C NOW: the lodger knocking in 102 (or 105)", 832, 420, 90); if (lodger) { lodger.awake = true; lodger.wait = 25; } }
		if (Seg(69)) {}
		if (At()) View2(mo, "bay C NOW: the lodger out", 832, 420, 90);
		if (Seg(69)) {}
		if (At()) { ScriptHang(green, 122); h.carried = null; View2(mo, "bay C NOW: old GREEN in 102 (GREEN left THEN in 122): no lodger", 832, 420, 90); }
		if (Seg(69)) {}
		if (At()) View2(mo, "the hall NOW toward bay C, old GREEN in 102: no lodger anywhere", 1100, 200, 160);
		if (Seg(69)) {}
		// 5. the belt's lever with its whole wall (2026-12-09: a picture as high as the wet bay's 280, on its own wall)
		if (At()) View2(mo, "the pump bay THEN: the belt's lever on the west wall, floor to ceiling", 1900, OFF + 745, 193, -14);
		if (Seg(69)) {}
		if (At()) View2(mo, "the wet bay NOW: where the belt's lever was (its dead plate), floor to ceiling", 1900, 700, 180, -14);
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); Done(); }
	}

	// === MODE=3: views for a person to judge (smoke_MAP24_3.cfg: a shot at 70 n) ===================================
	int viewN;
	string Face(int id) { Line l = h.FindLine(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "-"; }
	string Faces() { return String.Format("101 %s, 121 %s, 141 %s, 142 %s, 143 %s, 144 %s, 146 %s, 126 %s", Face(101), Face(121), Face(141), Face(142), Face(143), Face(144), Face(146), Face(126)); }
	void RawViews(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; mo.player.cheats |= CF_NOTARGET;
			// (2026-12-20: why the hall's first company THEN cannot be an ambush on the cause 64, "the two times first
			// joined": the ten-year door hangs THEN-BEFORE from the start, so the times count as joined at once)
			Info(String.Format("the times first joined at tic %d (cause 64 due %d), the ten-year door in %d", th.joinedAt, AjarThenHandler.JoinedDue(), ten && ten.frame ? ten.frame.args[0] : 0));
			Check("rawFacesBefore", Face(141) ~== "AJRAWFR" && Face(143) ~== "AJRAWFR" && Face(144) ~== "AJRAWFR", Faces());
			Check("instituteFacesLater", Face(121) ~== "AJFRAME" && Face(123) ~== "AJFRAME" && Face(124) ~== "AJFRAME" && Face(126) ~== "AJFRAME", Faces());
			Check("raw146NoDoorIn141", Face(146) ~== "AJRAWFR", Faces()); }
		// (2026-12-23) the Institute's dressing from the first tic
		if (At()) View(mo, "at the start: bay C NOW: record C, the maker's plate where the rig was", 832, 250, 90, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby THEN: the painting THE FIRST DOOR", 210, OFF + 416, 180, -14);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby NOW: the painting THE FIRST DOOR", 210, 416, 180, -14);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby THEN: the plan of the wing with its frames", 128, OFF + 370, 90, -20);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby NOW: the plan's board, the print gone from it, as ever", 128, 370, 90, -20);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: bay C THEN: record C, the frame's letter, the card and the maker's plate", 832, OFF + 250, 90, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: pier A BEFORE, 141 empty: the builders' doorway", 320, 2 * OFF + 830, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: pier C BEFORE, 142: the ten-year door's other leaf in the raw frame", 832, 2 * OFF + 470, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: pier D BEFORE, 144 empty", 1792, 2 * OFF - 410, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: pier 146 BEFORE, a raw frame in the brass pier", 610, 2 * OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the test room THEN: the pattern plate alone beside the empty frame A (no specimen, no record A)", 392, OFF + 680, 90, -14);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: bay C THEN: the maker's plate under the card", 912, OFF + 500, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "bay C NOW: the maker's plate where the rig was", 912, 500, 90, 8);
		if (Seg(69)) {}
		// GREEN hung BEFORE in 141: the door found
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH));
			View(mo, "GREEN in 141: pier A BEFORE with GREEN hung in 141", 320, 2 * OFF + 830, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room THEN: the pattern plate over the specimen beside 121", 392, OFF + 790, 90, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room NOW: the pattern plate aged beside old GREEN in 101", 392, 790, 90, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room THEN from the mouth: frame A, record A, the plates", 320, OFF + 600, 90, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: bay C THEN: the maker's plate under the card, the same", 912, OFF + 500, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: bay C THEN from where he takes the door at 122: the maker's plate to the right", 832, OFF + 520, 60, 4);
		if (Seg(69)) {}
		// (BEFORE's parts follow found: he has been THEN and NOW since GREEN was hung)
		if (At()) View(mo, "GREEN in 141: pier 146 BEFORE, brass inlaid BLUE as before", 610, 2 * OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) Check("instituteFace146WithADoorIn141", Face(146) ~== "AJFRAME", Faces());
		if (At()) { ScriptUnhang(green); PutBack(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		if (Seg(2)) {}
		if (At()) { Check("rawAgainWhenTakenDown", Face(141) ~== "AJRAWFR", Faces());
			View(mo, "141 empty again: pier A BEFORE, 141 empty again", 320, 2 * OFF + 830, 90); }
		if (Seg(69)) {}
		if (At()) { Check("raw146AgainWhenTakenDown", Face(146) ~== "AJRAWFR", Faces());
			// (2026-12-22, task map24-pit-far-side) the trial pit's far side 242: boards, no blue, until BLUE hangs BEFORE
			Check("pitBoardedShut", Face(242) ~== "AJRAWBD", Pit());
			Check("otherFarSidesAsBefore", Face(202) ~== "AJDR2" && Face(222) ~== "AJDR2" && Face(203) ~== "AJDR3" && Face(223) ~== "AJDR3" && Face(243) ~== "AJDR3", Pit());
			View(mo, "the trial pit BEFORE from its rail: the far side 242 boarded up, the pit's own wall over it", 560, 2 * OFF + 1010, 140, 25); }
		if (Seg(69)) {}
		if (At()) View(mo, "the trial pit BEFORE from its east rail: the west wall whole over the boards", 610, 2 * OFF + 1130, 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the trial pit BEFORE from its floor: the boards", 520, 2 * OFF + 1120, 180, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE west of the pit: the face over the far side's back, the yard's own wall", 60, 2 * OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) { ScriptHang(blue, 146); h.carried = null; Check("pitOpenWithBlueIn146", Face(242) == "", Pit());
			View(mo, "the trial pit BEFORE from its rail, BLUE hung in 146: the far side open", 560, 2 * OFF + 1010, 140, 25); }
		if (Seg(69)) {}
		if (At()) View(mo, "the trial pit BEFORE from its floor, BLUE hung in 146: the far side open", 520, 2 * OFF + 1120, 180, -8);
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(blue); PutBack(blue); Check("pitBoardedAgain", Face(242) ~== "AJRAWBD", Pit()); }
		// (2026-12-23, "MAP24: one history, as built") the builders' board BEFORE, bay C's card with the maker's plate, and
		// over BLUE's far side 222 THEN the store's own wall
		if (At()) View(mo, "the sealed store THEN: BLUE's far side 222, the store's own wall over it", 520, OFF + 1120, 180, -8);
		if (Seg(67)) {}
		if (At()) View(mo, "bay C THEN: the card and the maker's plate under it, whole", 912, OFF + 330, 90, -16);
		if (Seg(69)) {}
		if (At()) View(mo, "bay C THEN through the ten-year door in 122: the builders' board BEFORE in the doorway", 832, OFF + 480, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE as he comes out of 142: the builders' board", 832, 2 * OFF + 530, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: the builders' board close", 832, 2 * OFF + 408, 270, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE: the builders' board from its end and behind", 710, 2 * OFF + 200, 48, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "yard A BEFORE from the way to the plot's gate: the board, pier C, the old building", 560, 2 * OFF + 440, 340);
		if (Seg(69)) {}
		// the board stands BEFORE only and stops him; beside it he walks on, east (between it and the dig's rail) and west
		if (At()) { let it = ThinkerIterator.Create("AjarSiteBoard"); int n = 0, b = 0; Actor a; while (a = Actor(it.Next())) { n++; if (TimeOf(a) == AjarThen.T_BEFORE) b++; }
			Check("siteBoardBeforeOnly", n == 1 && b == 1, String.Format("%d, %d BEFORE", n, b)); Pose(mo, 832, 2 * OFF + 400, 270); WalkTo(832, 2 * OFF + 200); }
		if (Seg(40) && tt == 39) { walking = false; Keys(); Check("siteBoardStopsHim", mo.pos.y > 2 * OFF + 320, Where(mo)); Pose(mo, 960, 2 * OFF + 400, 270); WalkTo(960, 2 * OFF + 240); }
		if (Seg(50) && tt == 49) { walking = false; Keys(); Check("wayEastOfTheSiteBoard", mo.pos.y < 2 * OFF + 260, Where(mo)); Pose(mo, 700, 2 * OFF + 400, 270); WalkTo(700, 2 * OFF + 240); }
		if (Seg(50) && tt == 49) { walking = false; Keys(); Check("wayWestOfTheSiteBoard", mo.pos.y < 2 * OFF + 260, Where(mo)); }
		if (At()) {
			Console.Printf("AJARTEST leftHangingViews=%d", viewN); Done(); }
	}
	string Pit() { return String.Format("242 %s, 222 %s, 202 %s, 243 %s, 223 %s, 203 %s", Face(242), Face(222), Face(202), Face(243), Face(223), Face(203)); }
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void Views(Actor mo)
	{
		let sump = Basin(SUMP), cistern = Basin(CISTERN);
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; mo.player.cheats |= CF_NOTARGET; }
		// the start (2026-12-04): GREEN in 101, room A an ordinary room, the plot BEFORE railed
		if (At()) View(mo, "at the start: the start NOW: through room A's mouth, GREEN in 101 under its lamp", 320, 96, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: room A NOW: GREEN in 101, no watchers, the pattern plate alone", 320, 640, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: room A NOW, the north wall east of 101: whole (the plug), no brass door", 380, 720, 60);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: room A THEN: 121 empty, no card over it, no record A, the pattern plate east of it", 320, OFF + 600, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: bay C THEN: FRAMES OFF TEST ARE TO BE KEPT HUNG., the maker's plate under it", 912, OFF + 470, 90, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: bay C THEN: record C: FRAME C / DAYS ON TEST / 3 652", 752, OFF + 470, 90, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby NOW: the painting THE FIRST DOOR (aged)", 320, 96, 112);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby THEN, the plan with its frames", 128, OFF + 330, 90, -22);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby NOW, the plan's board, the print gone", 128, 330, 90, -22);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: yard A BEFORE: room A's plot railed off, its gate shut (keys 1 and 2), 141 empty", 320, 2 * OFF + 300, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the plot's gate close: its lock plates 1 and 2", 320, 2 * OFF + 440, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: pier A BEFORE close: the letter A alone (no fitters' tag), no watchers", 320, 2 * OFF + 760, 90, -25);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: yard A BEFORE: pier 146 plain, its trim plain", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: the lobby THEN: the painting THE FIRST DOOR", 320, OFF + 96, 112);
		if (Seg(69)) {}
		// GREEN hung BEFORE in 141: the door found
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH));
			View(mo, "GREEN in 141: the start NOW: through the mouth, old GREEN in 101", 320, 96, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room NOW: old GREEN in 101, fifty years, the grate before it; the brass door right", 320, 640, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room NOW: the brass door (no lock), the plug open before it", 380, 720, 60);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the start THEN: through the mouth, old GREEN in 121", 320, OFF + 96, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the test room THEN: old GREEN in 121, ten years, under ON TEST. DO NOT REMOVE.", 320, OFF + 600, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: bay C THEN: the card and the maker's plate, the same", 912, OFF + 470, 90, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: yard A BEFORE: GREEN new in 141 inside the railed plot, pier 142", 100, 2 * OFF + 500, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: yard A BEFORE: the brass pier 146 (inlaid BLUE), empty", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "the hall NOW from the lobby", 600, 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the hall THEN from the lobby", 600, OFF + 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "bay C THEN: the ten-year door on its rig in 122", 832, OFF + 320, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "yard B BEFORE from 143: the hoist's gantry and deck (down), its lever on its post", 1792, 2 * OFF + 700, 330);
		if (Seg(69)) {}
		if (At()) View(mo, "the stair's top THEN at its edge, the deck down: the shaft below, the gallery 48 over the top across it, the valve's lever beyond", 2150, OFF + 448, 16, 14);
		if (Seg(69)) {}
		if (At()) { Set(HOIST, 1); View(mo, "yard B BEFORE: the deck up (the lever pulled)", 1880, 2 * OFF + 300, 20); }
		if (Seg(69)) {}
		if (At()) View(mo, "the stair's top THEN at its edge, the deck up: top 80, deck 104, gallery 128, two steps of 24", 2150, OFF + 448, 16, 14);
		if (Seg(69)) {}
		if (At()) View(mo, "the hoist bay NOW: the same deck, a landing", 2100, 250, 60, -5);
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW, dry, from the hall: the bars, frame 103", 1792, 300, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "the sump NOW, dry, from the landing: the stair, the ledge with key 2", 1150, 420, 55, 15);
		if (Seg(69)) {}
		// (GREEN out of 141 from here to the first door's views)
		if (At()) { ScriptHang(green, 123); h.carried = null; Set(VALVE, 1); if (sump) sump.w = BOTTOM + 96; View(mo, "the sump NOW full (old GREEN in 103, the valve open): from the landing", 1150, 420, 55, 15); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW full, from the hall: old GREEN in 103 under water, through the bars", 1792, 300, 90, 8);
		if (Seg(69)) {}
		if (At()) View(mo, "the pump bay THEN, dry: GREEN in 123", 1792, OFF + 420, 90, 10);
		if (Seg(69)) {}
		// water through the clocked door: the cistern NOW running out into the pump bay THEN (held half way for the
		// two views while it runs), and after
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(clocked, 123); h.carried = null; cistern.w = CISTERN_FLOOR + 48; View(mo, "the pump bay THEN: the clocked door in 123, the cistern NOW running out through it (held half way)", 1712, OFF + 560, 68); }
		if (Seg(69)) cistern.w = CISTERN_FLOOR + 48;
		if (At()) { cistern.w = CISTERN_FLOOR + 48; View(mo, "the cistern NOW from its top step: running out through the clocked door in 103 (held half way)", 1792, 400, 90, 10); }
		if (Seg(69)) cistern.w = CISTERN_FLOOR + 48;
		if (At()) { cistern.w = CISTERN_FLOOR; View(mo, "the pump bay THEN after: the clocked door in 123, the cistern NOW beyond it dry", 1712, OFF + 560, 68); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cistern NOW after, from its top step: dry, the clocked door in 103", 1792, 400, 90, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN (GREEN's far side 223)", 1300, OFF + 600, 90);
		if (Seg(69)) {}
		if (At()) { PutBack(clocked); ScriptHang(green, 144); h.carried = null; if (sump) sump.w = BOTTOM - 32; View(mo, "the strongroom NOW: old GREEN in 104, key 1", 1792, -150, 270); }
		if (Seg(69)) {}
		// a door found in any pier (2026-12-05): GREEN in 144 (D), then 143 (E), then 142 (C): the pier's tag BEFORE,
		// the card beside its frame THEN and NOW (room A as it was)
		if (At()) View(mo, "found at D: pier D BEFORE with GREEN in 144: the fitters' tag under its letter", 1792, 2 * OFF - 400, 270, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "found at D: the strongroom NOW: the card ON TEST beside old GREEN in 104 (east of it)", 1760, -380, 300, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "found at D: the strongroom THEN: the card ON TEST beside old GREEN in 124", 1760, OFF - 380, 300, -8);
		if (Seg(69)) {}
		// (2026-12-05, PLAN.md "MAP24: found only once he has been away; the painting shows the pier") pier D BEFORE right
		// after GREEN is hung there (taken down a tic, hung again with the player BEFORE before it, Vadim's spot of
		// 2026-12-05 as near as known): no tag; then the same after a tic THEN: the tag. The painting with GREEN in 144:
		// pier A's, as ever
		if (At()) { View(mo, "found only once he has been away: pier D BEFORE right after GREEN is hung in 144, he has not left BEFORE: no tag", 1870, 2 * OFF - 250, 260); ScriptUnhang(green); h.carried = null; }
		if (At()) { ScriptHang(green, 144); h.carried = null; }
		if (Seg(68)) {}
		if (At()) Pose(mo, 1760, OFF - 380, 300);                // (a tic THEN, the strongroom)
		if (At()) View(mo, "found only once he has been away: pier D BEFORE, the same spot, after a tic THEN: the fitters' tag under D", 1870, 2 * OFF - 250, 260);
		if (Seg(68)) {}
		if (At()) View(mo, "the painting THE FIRST DOOR NOW, close (aged; GREEN in 144): pier A's as ever", 200, 416, 180, -25);
		if (Seg(69)) {}
		if (At()) View(mo, "the painting THE FIRST DOOR THEN, close (fresh; GREEN in 144): pier A's as ever", 200, OFF + 416, 180, -25);
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); Set(VALVE, 0); if (cistern) cistern.w = CISTERN_FLOOR; ScriptHang(green, 143); h.carried = null; Pose(mo, 1760, OFF + 620, 60); }
		if (At()) View(mo, "found at E: pier E BEFORE with GREEN in 143 (he has been THEN since): the fitters' tag", 1792, 2 * OFF + 660, 90, -18);
		if (Seg(68)) {}
		if (At()) View(mo, "found at E: the pump bay THEN: the card ON TEST beside old GREEN in 123 (east of it)", 1760, OFF + 620, 60, -6);
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(ten, 123); h.carried = null; ScriptHang(green, 142); h.carried = null; Pose(mo, 780, 440, 45); }
		if (At()) View(mo, "found at C: pier C BEFORE with GREEN in 142 (he has been NOW since): the fitters' tag", 832, 2 * OFF + 470, 90, -18);
		if (Seg(68)) {}
		if (At()) View(mo, "found at C: bay C NOW: the card ON TEST on the east wall by old GREEN in 102", 780, 440, 45, -8);
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); ScriptHang(ten, 122); h.carried = null; ScriptHang(green, 144); h.carried = null;
			View(mo, "the gallery THEN: the valve's lever", 2340, OFF + 600, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the cellar BEFORE (GREEN's far side 243)", 1300, 2 * OFF + 760, 90);
		if (Seg(69)) {}
		// the way out (PLAN.md, "MAP24: the way out built: BLUE hung fifty years ago"): unbuilt, then BLUE in 146
		// (2026-12-05: behind the brass door the vestibule with BLUE leaning and the hatch; the night room one clean room)
		// (GREEN in 141 for this view: the plug open, so that the brass door opens, as in play)
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH)); Use(mo, 464, 960, 270); View(mo, "the vestibule NOW from the brass door's threshold (the door opened): BLUE leaning against its east wall, face on", 464, 936, 5); }
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); View(mo, "the hatch from the vestibule: through it the night room", 464, 950, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW from the hatch: one clean room, nothing across it", 464, 1010, 90, 5);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW from its west end: the brass frame 106 (plain brass, any door), empty, nothing between", 400, 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW from its east end: BLUE's far side 202 (shut) behind the pane, the grate before it", 660, 1120, 180, 5);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW: the brass frame 106 close, empty, plain brass", 580, 1100, 10);
		if (Seg(69)) {}
		// (2026-12-11) the pane over BLUE's far side, and 106 taking any door
		if (At()) View(mo, "the night room NOW: close in front of the pane, looking west: BLUE's far side 202 (shut) behind it", 410, 1120, 180);
		if (Seg(69)) {}
		if (At()) { ScriptHang(blue, 105); h.carried = null; View(mo, "the recess behind the pane NOW (BLUE in 105): the room seen through the glass, the brass frame 106 at its far end", 358, 1120, 0); }
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(blue); PutBack(blue); ScriptHang(green, 106); h.carried = null; View(mo, "the night room NOW: GREEN hung in the brass frame 106 (GREEN's far side through it): no way out", 420, 1120, 0); }
		if (Seg(69)) {}
		if (At()) { ScriptUnhang(green); PutBack(green); }
		if (At()) View(mo, "the store THEN (the night room's place, sealed): BLUE's far side 222 west, shelves", 640, OFF + 1120, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN: frame 126 east (inlaid BLUE), empty", 420, OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: yard A BEFORE from 142: the plot's rail, pier 146 plain, the trial pit's rail", 832, 2 * OFF + 520, 110, 3);
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: yard A BEFORE: the trial pit from its rail, BLUE's far side 242 at its west end", 560, 2 * OFF + 1010, 140, 25);
		if (Seg(69)) {}
		if (At()) { ScriptHang(blue, 146); h.carried = null; View(mo, "the trial pit BEFORE from its floor (BLUE hung in 146: its far side open)", 520, 2 * OFF + 1120, 180); }
		if (Seg(69)) {}
		if (At()) View(mo, "at the start: yard A BEFORE: BLUE in pier 146, plain", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "the store THEN: old BLUE in 126, ten years", 420, OFF + 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, from its west end: old BLUE in 106, fifty years, open onto the room", 400, 1120, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, from its east end: BLUE's far side 202 open onto the brass frame, behind the pane", 660, 1120, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, close in front of the pane, looking west", 410, 1120, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the night room NOW built, from the hatch", 464, 1010, 60, 5);
		if (Seg(69)) {}
		// THE FIRST DOOR (PLAN.md, "The first door's loop made readable"): GREEN back in 141
		if (At()) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH));
			View(mo, "GREEN in 141: the lobby NOW from the start: the painting THE FIRST DOOR (aged) beside the mouth, old GREEN in 101", 320, 96, 112); }
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: yard A BEFORE: BLUE in the brass pier 146 (inlaid BLUE)", 600, 2 * OFF + 1060, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "GREEN in 141: the lobby THEN from the start: the painting THE FIRST DOOR (fresh) beside the mouth, old GREEN in 121", 320, OFF + 96, 112);
		if (Seg(69)) {}
		if (At()) View(mo, "the painting THE FIRST DOOR NOW, close (aged; GREEN in 141)", 260, 416, 180, -15);
		if (Seg(69)) {}
		if (At()) View(mo, "the painting THE FIRST DOOR THEN, close (fresh; GREEN in 141)", 260, OFF + 416, 180, -15);
		if (Seg(69)) {}
		if (At()) View(mo, "the plate beside frame A NOW: THE FIRST DOOR / FOUND HANGING / ON THIS SITE. / NOT OURS.", 392, 700, 90, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "the plate beside frame A THEN", 392, OFF + 700, 90, -18);
		if (Seg(69)) {}
		if (At()) View(mo, "pier A BEFORE from the gate (320, 520): GREEN in 141, the watchers", 320, 2 * OFF + 520, 90, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "pier A BEFORE: the fitters' tag under the letter A, close: FOUND / HANGING. / NOT OURS.", 320, 2 * OFF + 760, 90, -25);
		if (Seg(69)) {}
		if (At()) { ShutMouth(); PutBack(green);
			View(mo, "141 empty again (GREEN out of it): the lobby THEN: the painting the same", 320, OFF + 96, 112); }
		if (Seg(69)) {}
		if (At()) View(mo, "141 empty again: room A NOW: 101 empty (GREEN put back by script), the wall whole east of it", 320, 640, 90);
		if (Seg(69)) {}
		if (At()) { ScriptHang(blue, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH));
			View(mo, "the painting THE FIRST DOOR THEN, close, BLUE in 141: the green door as ever", 260, OFF + 416, 180, -15); }
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST leftHangingViews=%d", viewN);
	}
	// (the mouth shut at once, for the view)
	void ShutMouth() { if (green.frame == F(141)) ScriptUnhang(green); th.FollowFrames(); th.Snap(Cause(MOUTH)); }

	// === MODE=5: the tour of the look board (tools/look24.py; tools/board24_shots.sh, whose header numbers the
	// shots) ===========================================================================================================
	// A camera of its own (AjarTourCam24) at each view for 70 tics from tic 20 (tools/smoke_MAP24_5.cfg shoots every
	// 35: two a shot, the later kept). The player stays at the start, not drawn, no target; the ordinary company is
	// cleared every tic. Nothing is changed but for the one view of the cistern full (the valve opened THEN, shut
	// again at the next view): GREEN hung in 141 at tic 2 (so the test room is there). A view is x, y
	// (NOW's), angle, pitch, times (1 BEFORE, 2 THEN, 4 NOW: a shot at each, in that order; BEFORE is y + 2 OFF, THEN
	// y + OFF), what is done first (1 the valve opened, the cistern held full; 2 the valve shut, the cistern dry).
	static const double PLACES5[] = {
		// site (BEFORE)
		100, 200, 60, 0, 1, 0,         // yard A wide: frame 141 (GREEN), pier 142
		320, 640, 90, -6, 1, 0,        // frame 141 with GREEN in it, its letter
		832, 330, 90, -6, 1, 0,        // pier 142: the ten-year door's other leaf
		850, 1120, 180, -6, 1, 0,      // the brass pier 146
		560, 1010, 140, 25, 1, 0,      // the trial pit from its rail
		900, 520, 20, -10, 1, 0,       // the old building's west face, the site board
		880, 100, 10, 12, 1, 0,        // the dig from yard A
		2500, -600, 135, 0, 1, 0,      // yard B wide
		1792, 560, 90, -6, 1, 0,       // pier 143
		1792, -300, 270, -6, 1, 0,     // pier 144
		1900, 250, 25, -4, 1, 0,       // the hoist and its lever
		1950, 576, 180, -4, 1, 0,      // the old building's east face, the site board
		1720, -100, 180, 12, 1, 0,     // the dig from yard B
		// lobby
		320, 96, 90, 0, 6, 0,          // the start's view north through the mouth to frame A
		100, 300, 350, 0, 6, 0,        // the lobby east to the hall
		420, 256, 180, 0, 6, 0,        // frame B, the west wall
		320, 600, 90, 0, 6, 0,         // the test room: the notice, the record, the watchers
		380, 720, 60, 0, 4, 0,         // the brass door NOW
		// hall
		700, 200, 0, 0, 6, 0,          // along the hall, east
		2000, 200, 180, 0, 6, 0,       // along the hall, west
		832, 300, 90, 0, 6, 0,         // bay C
		1300, 340, 300, 0, 6, 0,       // the south wall: the charts, STRONGROOM
		2100, 60, 60, -4, 6, 0,        // the hoist bay and the stair
		2150, 448, 16, 14, 6, 0,       // the stair top's edge: the shaft, the gallery
		2340, 600, 0, 0, 6, 0,         // the gallery: the valve's plate and lever
		// water
		1792, 420, 90, 10, 2, 0,       // the pump bay THEN from the steps
		1720, 640, 20, 0, 2, 0,        // the pump bay THEN inside: the gauge panel
		1792, 400, 90, 30, 4, 0,       // the cistern NOW from its top step, dry: the steps down, the tide line
		1792, 400, 90, 30, 4, 1,       // the cistern NOW from its top step, full to the tide line (the valve opened THEN)
		// stores
		1300, 600, 90, 0, 2, 2,        // the store THEN: GREEN's far side 223 (the valve shut again)
		1100, 480, 40, 0, 2, 0,        // the store THEN: its racking
		1150, 420, 55, 15, 4, 0,       // the sump NOW from the landing
		1250, 900, 250, 0, 4, 0,       // the sump NOW from the bottom
		1792, -150, 270, 0, 6, 0,      // the strongroom
		640, 1120, 180, 0, 2, 0,       // the sealed store THEN: shelves, BLUE's far side 222
		1300, 760, 90, 0, 1, 0,        // the cellar BEFORE: GREEN's far side 243
		// pictures
		832, 440, 90, -22, 7, 0,       // letter C
		320, 780, 90, -22, 6, 0,       // the notice over frame A
		208, 790, 90, -8, 6, 0,        // record A
		128, 330, 90, -22, 6, 0,       // the plan (lobby)
		900, 576, 0, -18, 1, 0,        // the plan BEFORE (the site board, yard A)
		512, 380, 90, -20, 6, 0,       // the name
		1792, 200, 90, -20, 6, 0,      // the sign PUMP BAY
		1792, 200, 270, -16, 6, 0,     // the sign STRONGROOM
		1800, 640, 0, -4, 6, 0,        // the pump's panel
		2480, 512, 0, -10, 6, 0,       // the valve's plate
		2130, 448, 180, -10, 6, 0,     // the hoist's plate
		960, 220, 270, -14, 6, 0,      // chart 1
		1280, 220, 270, -14, 6, 0,     // chart 2
		// things
		316, 700, 90, 4, 7, 0,         // the watchers by frame A
		800, 870, 25, 6, 1, 0,         // heaps by the old building and pier 142
		1000, 200, 80, 6, 6, 0,        // a heap and a barrow in the hall
		450, 200, 30, 6, 1, 0,         // a barrow in yard A
		2120, 250, 345, 4, 6, 0        // the hoist bay's heap and barrow
	};
	AjarTourCam24 tourCam;
	int tourAction;

	void Tour(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		// the board shows the level with GREEN hung BEFORE in 141
		if (tic == 2) { ScriptHang(green, 141); h.carried = null; th.FollowFrames(); th.Snap(Cause(MOUTH)); }
		if (tic == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		let cistern = Basin(CISTERN);
		if (tourAction == 1 && cistern) cistern.w = CISTERN_FLOOR + 96;
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = 0;
		for (int v = 0; v * 6 < PLACES5.Size(); v++)
		{
			int mask = int(PLACES5[v * 6 + 4]);
			for (int t = 2; t >= 0; t--)
			{
				if (!(mask & (1 << (2 - t)))) continue;
				k++;
				if (k - 1 != i) continue;
				double x = PLACES5[v * 6], y = PLACES5[v * 6 + 1] + t * OFF;
				int act = int(PLACES5[v * 6 + 5]);
				if (act == 1) { Set(VALVE, 1); tourAction = 1; if (cistern) cistern.w = CISTERN_FLOOR + 96; }
				if (act == 2) { tourAction = 0; Set(VALVE, 0); if (cistern) cistern.w = CISTERN_FLOOR; }
				if (!tourCam) tourCam = AjarTourCam24(Actor.Spawn("AjarTourCam24", (x, y, 0)));
				tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
				tourCam.angle = PLACES5[v * 6 + 2];
				tourCam.pitch = PLACES5[v * 6 + 3];
				tourCam.ClearInterpolation();
				mo.player.camera = tourCam;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=%d %s (%d,%d) %d", i, v, timeNames[t], int(x), int(y - t * OFF), int(PLACES5[v * 6 + 2]));
				return;
			}
		}
		if (i == k) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", k);
	}

	// --- the camera at pier D BEFORE and the photograph (PLAN.md, "The photograph at the lodge, as built") --------
	// MODE=8 the checks: (a) a colour door hung first in another pier BEFORE (143): no click; (b) GREEN
	// hung in 144: CLICK_DELAY tics later the click (once), the flash's light at the lens for its TICS, the photograph
	// THEN and NOW there from the first tic and through all of it, one each; (c) taken down and hung again: no second
	// click; (d) the camera: solid, its
	// place clear 64 round it, a walk from pier E to pier D not stopped. MODE=9 the views (tools/smoke_MAP24_9.cfg),
	// MODE=10 the flag across a save and a load (tools/smoke_MAP24_10.cfg).
	const CAM_X = 1952; const CAM_Y = -320;          // NOW's coordinates (BEFORE: + 2 OFF)
	const CAM_PARTS = 20;
	const B2 = 2 * OFF;
	AjarCamera24 Cam() { return LH().camera; }
	int Flashes() { int n = 0; let it = ThinkerIterator.Create("AjarCameraFlash"); while (it.Next()) n++; return n; }
	int CamParts() { int n = 0; let it = ThinkerIterator.Create("AjarCamPart"); while (it.Next()) n++; return n; }
	// the photographs shown: bit 1 THEN's (frame A), bit 2 NOW's (frame B), each where it hangs; -1 one missing, wrong or
	// doubled (every one in the level is counted)
	int Photos()
	{
		int n = 0, bits = 0;
		let it = ThinkerIterator.Create("AjarLodgePhoto");
		AjarLodgePhoto ph;
		while (ph = AjarLodgePhoto(it.Next()))
		{
			int t = TimeOf(ph);
			bool where = abs(ph.pos.x - 1) < 0.01 && abs(ph.pos.y - t * OFF - 320) < 0.01 && ph.frame == (t == 0 ? 1 : 0) && ph.bWallSprite;
			if (!where || t == 2) return -1;
			n++;
			if (!ph.bInvisible) bits |= t == 1 ? 1 : 2;
		}
		return n == 2 ? bits : -1;
	}
	string CamSaid()
	{
		let l = LH();
		let c = Cam();
		return String.Format("held %d, clicked %d at %d, clickAt %d, shots %d, flashes %d, photos %d; t=%d", l.held, l.clicked, l.clickedAt,
			l.clickAt, c ? c.shots : -1, Flashes(), Photos(), level.maptime);
	}
	// blocking lines within d of p, solid things within d of p (but the camera itself)
	int LinesNear(Vector2 p, double d)
	{
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.sidedef[1] && !(l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_BLOCK_PLAYERS))) continue;
			Vector2 a = l.v1.p, b = l.v2.p, ab = b - a;
			double u = clamp(((p - a) dot ab) / (ab dot ab), 0., 1.);
			if ((a + ab * u - p).Length() < d) n++;
		}
		return n;
	}
	int ThingsNear(Actor c, double d)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a != c && a.bSolid && !(a is "PlayerPawn") && (a.pos.xy - c.pos.xy).Length() < d + a.radius) n++;
		return n;
	}
	int StepsNear(Vector2 p, double d)                // ground round it not at the camera's floor
	{
		double z = FloorAt(p);
		int n = 0;
		for (int k = 0; k < 32; k++) for (double r = 8; r <= d; r += 8) if (abs(FloorAt(p + Actor.AngleToVector(k * 11.25) * r) - z) > 0.01) n++;
		return n;
	}
	int hungAt;
	double closest;
	// what the level's first tic leaves: this handler's tic 1 (level time 0) runs before the things' PostBeginPlay, which
	// gives each print its frame, so it is read at the head of the next
	void PhotoAtFirstTic()
	{
		if (tic != 2) return;
		Check("photographNowFromTheFirstTic", Photos() >= 0 && (Photos() & 2) && !LH().clicked, CamSaid());
		Check("photographThenFromTheFirstTic", Photos() >= 0 && (Photos() & 1) && !LH().clicked, CamSaid());
	}
	void Camera(Actor mo)
	{
		let l = LH();
		PhotoAtFirstTic();
		if (Seg(15)) {}
		if (At())
		{
			let c = Cam();
			Check("cameraThere", c && TimeOf(c) == 2 && (c.pos.xy - (CAM_X, CAM_Y + B2)).Length() < 0.01 && abs(c.pos.z - FloorAt(c.pos.xy)) < 0.01,
				c ? Where(c) : "no camera");
			if (!c) { Done(); return; }
			Check("cameraBody", c.bSolid && !c.bShootable && abs(c.radius - 10) < 0.01 && c.height >= 56 && CamParts() == CAM_PARTS,
				String.Format("solid %d shootable %d radius %.0f height %.0f, %d pieces", c.bSolid, c.bShootable, c.radius, c.height, CamParts()));
			Check("cameraFacesPierD", abs(Actor.DeltaAngle(c.angle, VectorAngle(1792 - CAM_X, -512 - CAM_Y))) < 3, String.Format("angle %.1f", c.angle));
			Check("cameraClear64", LinesNear(c.pos.xy, c.radius + 64) == 0 && ThingsNear(c, c.radius + 64) == 0 && StepsNear(c.pos.xy, c.radius + 64) == 0,
				String.Format("lines %d, solid things %d, steps %d within %.0f", LinesNear(c.pos.xy, c.radius + 64), ThingsNear(c, c.radius + 64),
				StepsNear(c.pos.xy, c.radius + 64), c.radius + 64));
			Check("noShotAtStart", !l.clicked && !l.clickAt && Flashes() == 0 && Photos() == 3 && c.shots == 0, CamSaid());
			Check("soundDefined", int(Sound("ajar/shutter")) > 0);
			// (d) the walk from pier E's mouth to pier D's, as he goes: the camera 160 east of it
			Pose(mo, 1792, 700 + B2, 270);
			closest = 1e9;
			WalkTo(1792, -470 + B2);
		}
		if (Seg(400)) { if (Cam()) closest = min(closest, (mo.pos.xy - Cam().pos.xy).Length()); }
		if (At())
		{
			Check("walkEtoD", mo.pos.y - B2 < -460 && abs(mo.pos.x - 1792) < 8, Where(mo) .. String.Format("; nearest the camera %.0f", closest));
			Check("walkPassesCamera", closest > Cam().radius + mo.radius + 64, String.Format("nearest %.0f", closest));
			// (a) GREEN hung first in pier E's frame 143, BEFORE
			Pose(mo, 1792, 700 + B2, 90);
			ScriptHang(green, 143);
			h.carried = null;
		}
		if (Seg(60)) {}
		if (At())
		{
			Check("otherPierHeld", (l.held & 4) && !(l.held & 8), CamSaid());
			Check("otherPierNoClick", !l.clicked && !l.clickAt && Flashes() == 0 && Photos() == 3 && Cam().shots == 0, CamSaid());
			InHand(green);
		}
		if (Seg(20)) {}
		// (b) GREEN hung in 144, he north of its mouth
		if (At())
		{
			Pose(mo, 1792, -470 + B2, 270);
			ScriptHang(green, 144);
			h.carried = null;
			hungAt = level.maptime;
		}
		if (Seg(1)) {}
		if (At()) Check("clickWaits", (l.held & 8) && !l.clicked && l.clickAt - hungAt >= AjarLeftHanging.CLICK_DELAY && l.clickAt - hungAt <= AjarLeftHanging.CLICK_DELAY + 1 && Photos() == 3,
			CamSaid() .. String.Format("; hung at %d", hungAt));
		if (Seg(14)) {}
		if (At()) Check("noClickBefore17", !l.clicked && Flashes() == 0 && Cam().shots == 0, CamSaid());
		if (Seg(1)) {}
		if (At())
		{
			let fl = l.flash;
			Check("clickAt17", l.clicked && l.clickedAt - hungAt >= AjarLeftHanging.CLICK_DELAY && l.clickedAt - hungAt <= AjarLeftHanging.CLICK_DELAY + 1 && Cam().shots == 1,
				CamSaid() .. String.Format("; %d tics after the hang", l.clickedAt - hungAt));
			Check("flashAtLens", fl && Flashes() == 1 && (fl.pos - Cam().LensAt()).Length() < 0.5 && fl.Lit(), fl ? Where(fl) : "no flash");
			Check("photographTheSameAfterTheClick", Photos() == 3, CamSaid());
		}
		if (Seg(3)) {}
		if (At()) Check("flashStillLit", Flashes() == 1 && l.flash && l.flash.Lit(), CamSaid());
		if (Seg(4)) {}
		if (At()) Check("flashGone", Flashes() == 0, CamSaid() .. String.Format(" (lit %d tics)", AjarCameraFlash.LIT_TICS));
		// (c) taken down and hung again
		if (At()) InHand(green);
		if (Seg(30)) {}
		if (At()) { Check("photographStaysTaken", Photos() == 3 && !(l.held & 8), CamSaid()); ScriptHang(green, 144); h.carried = null; }
		if (Seg(60)) {}
		if (At()) Check("noSecondClick", (l.held & 8) && l.clicked && Cam().shots == 1 && Flashes() == 0 && !l.clickAt && Photos() == 3, CamSaid());
		if (At()) { InHand(green); }
		if (Seg(5)) {}
		if (At()) { ScriptHang(green, 143); h.carried = null; }
		if (Seg(40)) {}
		if (At()) { Check("otherPierAfterNothing", Cam().shots == 1 && Photos() == 3, CamSaid()); Done(); }
	}

	// MODE=10: a save before the click (the cfg: `save` at 20) and its load (at 30): the photograph hangs THEN and
	// NOW; then the click, a save and its load: the flag, the photograph and the pieces come back as they were, and a hang
	// again in 144 after the load does nothing
	transient bool alive;                  // (not saved: false again after a load)
	int loadedAt, earlyAt;
	void CameraSaved(Actor mo)
	{
		let l = LH();
		PhotoAtFirstTic();
		if (tic > 1 && !alive && !l.clicked && !earlyAt)
		{
			earlyAt = tic;
			Check("loadedBeforeClick", Photos() == 3 && !l.clickAt, CamSaid());
		}
		else if (tic > 1 && !alive && !loadedAt)
		{
			loadedAt = tic;
			Info(String.Format("loaded at tic %d (level time %d)", tic, level.maptime));
		}
		alive = true;
		if (!loadedAt)
		{
			if (Seg(45)) {}
			if (At()) { Check("loadedBeforeClickStays", earlyAt && Photos() == 3, CamSaid()); Pose(mo, 1792, -470 + B2, 270); ScriptHang(green, 144); h.carried = null; hungAt = level.maptime; }
			if (Seg(40)) {}
			if (At()) { Check("savedAfterClick", l.clicked && Cam().shots == 1 && Photos() == 3, CamSaid()); InHand(green); }
			return;
		}
		int t = tic - loadedAt;
		if (t == 5)
		{
			Check("loadedClicked", l.clicked && Cam() && Cam().shots == 1 && Photos() == 3 && CamParts() == CAM_PARTS && !(l.held & 8),
				CamSaid() .. String.Format("; pieces %d", CamParts()));
			Pose(mo, 1792, -470 + B2, 270);
			ScriptHang(green, 144);
			h.carried = null;
		}
		if (t == 50)
		{
			Check("loadedNoSecondClick", (l.held & 8) && Cam().shots == 1 && Flashes() == 0 && Photos() == 3, CamSaid());
			Done();
		}
	}

	// === MODE=12: the hall's first company THEN comes once he stands THEN (task map24-company, 2026-12-20) =========
	// STORY.md, "Monsters THEN, the rule": the nine of map_lefthanging's "hall then" are ambushers (cause 63) on the
	// cause 18, which AjarLeftHanging sets the first tic he stands THEN. Nothing is cleared in this mode until the
	// company has come and been counted, and the ambushers stay as in play until then (keepAmbushers); the player is
	// not a target and cannot be hurt
	const COMPANY = 18;
	int total0, company0, firstThen, firstThenTime, loaded12;
	transient bool alive12;                // (not saved: false again after a load)
	Array<double> coX, coY;                // the company's spots, kinds: its AjarAmbush things at the start
	Array<int> coKind;
	Array<Actor> came;                     // what came THEN after the start (WorldThingSpawned): where, when, what
	Array<double> cameX, cameY;
	Array<int> cameAt;
	Array<string> cameCls;
	int CompanyArg() { return COMPANY * 16 + 1; }
	bool InHallThen(Actor a) { return InBox(a, 1, 640, 0, 2432, 400); }    // the hall and its hoist bay, THEN
	int MonstersThen(bool hall)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && !(a is "PlayerPawn") && TimeOf(a) == AjarThen.T_THEN && (!hall || InHallThen(a))) n++;
		return n;
	}
	int CameAlive() { int n = 0; for (int i = 0; i < came.Size(); i++) if (came[i]) n++; return n; }
	// the company's spots each met by one that came there, of its kind: within 9 of it as it is seen the tic it came
	// (WorldThingSpawned comes once it has taken its first step: 8 at most, as Doom's walkers move)
	int SpotsMet()
	{
		Array<int> used;
		int n = 0;
		for (int i = 0; i < coX.Size(); i++)
		{
			string want = AjarHandler.AmbushClass(coKind[i]).GetClassName();
			for (int j = 0; j < came.Size(); j++)
			{
				if (!came[j] || used.Find(j) < used.Size() || !(cameCls[j] ~== want)) continue;
				if (((cameX[j], cameY[j]) - (coX[i], coY[i])).Length() <= 9) { used.Push(j); n++; break; }
			}
		}
		return n;
	}
	string CameSaid()
	{
		string s = String.Format("came %d (alive or dead, not removed %d), spots met %d of %d", came.Size(), CameAlive(), SpotsMet(), coX.Size());
		let co = Cause(COMPANY);
		int lo = 99999, hi = -99999;
		for (int j = 0; j < came.Size(); j++) { lo = min(lo, cameAt[j]); hi = max(hi, cameAt[j]); }
		if (co && came.Size()) s = s .. String.Format(", %d..%d tics after the cause", lo - co.changedAt, hi - co.changedAt);
		return s;
	}
	string CoSaid()
	{
		let co = Cause(COMPANY);
		string c = co ? String.Format("cause 18: setting %d, reached %d, set %d times, at %d", co.setting, co.reached, co.timesSet, co.changedAt) : "no cause 18";
		return String.Format("%s; to come %d; %s; monsters THEN %d, in the hall THEN %d; total %d (at the start %d); the player %s",
			c, ToCome(63, CompanyArg()), CameSaid(), MonstersThen(false), MonstersThen(true), level.total_monsters, total0, Where(players[consoleplayer].mo));
	}
	bool NothingMore()
	{
		let co = Cause(COMPANY);
		return co && co.setting == 1 && co.timesSet == 1 && ToCome(63, CompanyArg()) == 0 && came.Size() == company0 && SpotsMet() == company0;
	}
	void CompanyThen(Actor mo)
	{
		if (tic > 1 && !alive12 && !loaded12) { loaded12 = tic; Info(String.Format("loaded at tic %d (level time %d)", tic, level.maptime)); }
		alive12 = true;
		let co = Cause(COMPANY);
		if (tic == 2) Info(String.Format("the level's monster total at the start %d (skill %d)", total0, G_SkillPropertyInt(SKILLP_ACSReturn)));
		if (!co) { if (tic == 3) { Check("companyCause", false, "no cause 18 in this map"); Done(); } return; }
		if (!firstThen && TimeOf(mo) == AjarThen.T_THEN)
		{
			firstThen = tic;
			firstThenTime = level.maptime;
			Info(String.Format("his first tic THEN: test tic %d, level time %d; %s; on the screen: \"%s\"", tic, level.maptime, CoSaid(), h.said));
		}
		if (firstThen && tic == firstThen + 1) Pose(mo, 400, OFF + 200, 0);        // in the lobby THEN, facing the hall
		if (firstThen && tic == firstThen + 2)
			Check("causeSetOnHisFirstTicThen", co.setting == 1 && co.timesSet == 1 && abs(co.changedAt - firstThenTime) <= 1 && came.Size() == 0 && ToCome(63, CompanyArg()) == company0,
				String.Format("first THEN at %d; ", firstThenTime) .. CoSaid());
		if (firstThen && tic == firstThen + 35) Info(String.Format("on the screen 35 tics after his first step THEN: \"%s\"", h.said));
		if (loaded12) { CompanyLoaded(mo, co, tic - loaded12); return; }
		if (Seg(2) && tt == 1)
		{
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(it.Next()))
				if (a.args[0] == 63 && a.args[4] == CompanyArg()) { coX.Push(a.pos.x); coY.Push(a.pos.y); coKind.Push(a.args[1]); }
			company0 = coX.Size();
			string kinds = "";
			for (int i = 0; i < coX.Size(); i++) kinds = kinds .. String.Format(" %s at (%.0f,%.0f)", AjarHandler.AmbushClass(coKind[i]).GetClassName(), coX[i], coY[i] - OFF);
			Info("the company's spots THEN:" .. kinds);
			Check("noCompanyAtTheStart", company0 == 9 && MonstersThen(true) == 0 && co.setting == 0 && !co.reached && TimeOf(mo) == AjarThen.T_NOW, CoSaid());
			Info(String.Format("monsters THEN at the start, anywhere: %d", MonstersThen(false)));
		}
		// the clocked door taken in the lobby and hung in 105 (as MODE=1); he stays NOW
		if (At()) { Pose(mo, 100, 170, 270); clocked.Used(mo); }
		if (At()) Use(mo, 42, 256, 180);
		if (At()) Check("clockedIn105", clocked.frame == F(105) && shadow.frame == F(125), DoorsSaid());
		if (Seg(70) && tt == 69) Check("notSetWhileHeIsNow", co.setting == 0 && !co.reached && ToCome(63, CompanyArg()) == company0 && came.Size() == 0 && MonstersThen(true) == 0 && TimeOf(mo) == AjarThen.T_NOW, CoSaid());
		if (Seg(40)) {}
		// through 105 into the lobby THEN: his first step THEN (posed facing the hall the tic after; the first shot)
		if (At()) { h.said = ""; Through(mo, 60, 256, 180); }
		if (Seg(100) && tt == 99)
		{
			Check("theNineCame", firstThen > 0 && ToCome(63, CompanyArg()) == 0 && came.Size() == company0 && CameAlive() == company0, CoSaid());
			Check("atTheirSpots", SpotsMet() == company0, CameSaid());
			int lo = 99999, hi = -99999;
			for (int j = 0; j < came.Size(); j++) { lo = min(lo, cameAt[j] - co.changedAt); hi = max(hi, cameAt[j] - co.changedAt); }
			Check("aboutASecondAfter", came.Size() && lo >= 15 && hi <= 60, CameSaid());
			Check("monsterTotalAsBefore", level.total_monsters == total0 + company0, String.Format("total %d = at the start %d + the company %d", level.total_monsters, total0, company0));
			// from here the company holds still (dormant: it does not crowd the doors the walks go through), and any
			// other ambush that comes is taken away as in the other modes (the last fight NOW)
			for (int j = 0; j < came.Size(); j++) if (came[j] && came[j].health > 0) came[j].Deactivate(null);
			h.keepAmbushers = false;
			// ... and the level's own monsters go, as in the other modes: awake by now, they gather where he is, and stood
			// in his way at the door in half the runs of the walks after the load (in the doorway, or on the very spot
			// where Through sets him down: he could not move; PLAN.md, "MAP24: MODE 12 after the load")
			for (int j = 0; j < came.Size(); j++) if (came[j]) kept.Push(came[j]);
			ClearOrdinary();
		}
		// NOW and THEN again: nothing more
		if (At()) Through(mo, 60, OFF + 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("backNow", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); }
		if (Seg(70) && tt == 69) Check("nothingMoreWhileNow", NothingMore(), CoSaid());
		if (At()) Through(mo, 60, 256, 180);
		if (Seg(24) && tt == 23) { Keys(); Check("thenAgain", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); }
		if (Seg(100) && tt == 99) Check("nothingMoreThenAgain", NothingMore(), CoSaid());
		// GREEN in 141 (by script, as MODE=2) while he stands THEN in the lobby (at his first step THEN 141 is always
		// empty: BEFORE, where it is, is reached only from THEN): nothing more
		if (At()) { Pose(mo, 300, OFF + 300, 0); ScriptHang(green, 141); h.carried = null; }
		if (Seg(70) && tt == 69) Check("greenIn141NothingMore", Cause(MOUTH).setting == 1 && TimeOf(mo) == AjarThen.T_THEN && NothingMore(), CoSaid() .. "; " .. MarksSaid());
		if (At()) Info(String.Format("ready for the save at tic %d", tic));
	}
	// after the load (tools/smoke_MAP24_12.cfg): the cause and the company as they were; NOW and THEN again, nothing more
	void CompanyLoaded(Actor mo, AjarThenCause co, int t)
	{
		if (t == 5) Check("loadedAsSaved", NothingMore() && CameAlive() == company0, CoSaid());
		if (t == 35) Through(mo, 60, OFF + 256, 180);
		if (t == 59) { Keys(); Check("loadedBackNow", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); }
		if (t == 95) Through(mo, 60, 256, 180);
		if (t == 119) { Keys(); Check("loadedThenAgain", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); }
		if (t == 180) { Check("loadedNothingMore", NothingMore() && Cause(MOUTH).setting == 1, CoSaid()); Done(); }
	}

	// === MODE=13: what the fitters did BEFORE, over a save and a load (task map24-found-save-load, 2026-12-30) =========
	// tools/smoke_MAP24_13.cfg saves twice and loads twice; the test's own state goes back with a load as the level's
	// does, so `loads13` tells which of the three parts runs: 0 from the start (he goes away with no load between: the
	// first save lies in it, before he goes), 1 from the first save (and the second save in it, once it is found), 2 from
	// the second. What is looked at is what is drawn: the sides' and sectors' textures, the decor shown or not (Shown,
	// and Pictures: all of the level's, noted before each save and compared after its load)
	transient bool alive13;                // (not saved: false again after a load)
	int loads13, loadedAt13;
	int saidOnce, saidFifty, saidMore;     // the lines heard since the start or the last load
	string heard13;
	int badTics;                           // of a watch: tics on which pier A's or pier D's own is not as it should be
	int monstersCame, shots13;
	Array<string> pics;
	void Pictures(Array<string> to)
	{
		to.Clear();
		for (int i = 0; i < level.sides.Size(); i++) for (int k = 0; k < 3; k++) to.Push(TexMan.GetName(level.sides[i].GetTexture(k)));
		for (int i = 0; i < level.sectors.Size(); i++) for (int k = 0; k < 2; k++) to.Push(TexMan.GetName(level.sectors[i].GetTexture(k)));
		let it = ThinkerIterator.Create("AjarHangingDecor");
		AjarHangingDecor d;
		while (d = AjarHangingDecor(it.Next())) to.Push(String.Format("%s at (%.0f,%.0f) frame %d %s", d.GetClassName(), d.pos.x, d.pos.y, d.frame, d.bInvisible ? "hidden" : "shown"));
	}
	// how many of the level's pictures are not as noted; `diff13` names the first few
	string diff13;
	int PicturesChanged()
	{
		Array<string> now;
		Pictures(now);
		diff13 = "";
		if (now.Size() != pics.Size()) { diff13 = String.Format("%d pictures, %d noted", now.Size(), pics.Size()); return -1; }
		int n = 0;
		for (int i = 0; i < now.Size(); i++) if (now[i] != pics[i]) { if (n++ < 6) diff13 = diff13 .. String.Format(" #%d %s was %s;", i, now[i], pics[i]); }
		return n;
	}
	void Hear()
	{
		if (h.said == "") return;
		if (Said("A door was found here.")) saidOnce++;
		else if (Said("Fifty years on it hangs")) saidFifty++;
		else saidMore++;
		heard13 = heard13 .. " [" .. h.said .. "]";
		h.said = "";
	}
	// pier A's own (its tag, the watchers, the brass pier 146) and pier D's own (its tag) BEFORE both there, or neither
	bool PiersShow(int hh) { return ShowsBy(BY_A, hh, EARLY) && ShowsBy(BY_D, hh, EARLY); }
	bool LaterShow(int hh) { return ShowsBy(BY_A, hh, LATER) && ShowsBy(BY_D, hh, LATER); }
	void WatchPiers(int hh) { if (!PiersShow(hh)) badTics++; }
	string Saved13()
	{
		let lh = LH();
		return String.Format("held %d found %d; BEFORE pier A's %d of %d parts, D's %d of %d; pier A wears %s, pier D %s; the painting NOW %s THEN %s; heard: found %d, fifty %d, other %d;%s bad tics %d; clicks %d; t=%d",
			lh.held, lh.found, lh.Shown(BY_A, EARLY), lh.ShownParts(BY_A, EARLY), lh.Shown(BY_D, EARLY), lh.ShownParts(BY_D, EARLY),
			PartAt(288, B2 + 912, 352, B2 + 912, Side.top), PartAt(1760, B2 - 512, 1824, B2 - 512, Side.top), PaintingAt(0), PaintingAt(1),
			saidOnce, saidFifty, saidMore, heard13, badTics, Cam() ? Cam().shots : -1, level.maptime);
	}
	void AtPierA(Actor mo) { Pose(mo, 320, B2 + 690, 90, -14); }
	void AtPierD(Actor mo) { Pose(mo, 1792, B2 - 330, 270, -14); }
	// through the ten-year door out of yard A into bay C THEN, and back by it 30 tics later
	void AwayAndBack(Actor mo, string n)
	{
		if (At()) Through(mo, 832, B2 + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check(n .. "AwayThen", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); }
		if (Seg(30)) {}
		if (At()) Through(mo, 832, OFF + 516, 90);
		if (Seg(24) && tt == 23) { Keys(); Check(n .. "BackBefore", TimeOf(mo) == AjarThen.T_BEFORE, Where(mo)); }
	}
	void FoundSaved(Actor mo)
	{
		let lh = LH();
		if (tic > 1 && !alive13)
		{
			loads13++;
			loadedAt13 = tic;
			badTics = saidOnce = saidFifty = saidMore = monstersCame = 0;
			heard13 = "";
			Info(String.Format("load %d at tic %d (level time %d)", loads13, tic, level.maptime));
		}
		alive13 = true;
		Hear();
		if (loads13) cur = loadedAt13;
		if (loads13 == 0) FoundFirst(mo, lh);
		else if (loads13 == 1) FoundLoadedBefore(mo, lh);
		else FoundLoadedAfter(mo, lh);
	}
	// a part's end, before the load that takes the counts back to the save's: so the last line (Done) counts the checks up
	// to the two saves and after the second load only, and these two lines have the rest
	void PartDone() { Console.Printf("AJARTEST foundSavedPart%d=%d checks=%d failed=%d (ready for the load at tic %d)", loads13, !fails, checks, fails, tic); }
	void FoundFirst(Actor mo, AjarLeftHanging lh)
	{
		if (Seg(10) && tt == 9) Check("nothingAtTheStart", PiersShow(0) && LaterShow(0) && !lh.found && Institute() && InstituteHung(), Saved13());
		if (At()) { if (ten.frame != F(122)) ScriptHang(ten, 122); InHand(green); }
		if (At()) Use(mo, 320, B2 + 870, 90);
		if (At()) { Check("greenHungIn141", green.frame == F(141) && !h.carried, DoorsSaid()); InHand(blue); }
		if (At()) Use(mo, 1792, B2 - 470, 270);
		if (At()) { Check("blueHungIn144", blue.frame == F(144) && !h.carried, DoorsSaid()); h.said = ""; heard13 = ""; saidMore = 0; }
		// pier D (a picture at wait 40), then pier A while the first save is made
		if (At()) AtPierD(mo);
		if (Seg(45)) {}
		if (At()) { AtPierA(mo); badTics = 0; }
		if (Seg(120))
		{
			WatchPiers(0);
			if (tt == 20) { Check("notFoundBeforeTheSave", PiersShow(0) && LaterShow(1) && !lh.found && !lh.saidFound && Institute() && lh.Consistent(), Saved13()); Pictures(pics); Info(String.Format("%d pictures noted", pics.Size())); }
			if (tt == 119) Check("notFoundWhileHeStays", !badTics && saidOnce == 0 && PicturesChanged() == 0, Saved13() .. "; changed:" .. diff13);
		}
		AwayAndBack(mo, "first");
		if (At()) { AtPierA(mo); badTics = 0; Check("foundWithNoLoad", PiersShow(1) && LaterShow(1) && saidOnce == 1 && lh.found == (BY_A | BY_D), Saved13()); }
		if (At()) PartDone();
	}
	// loaded: the save made before he had been away
	void FoundLoadedBefore(Actor mo, AjarLeftHanging lh)
	{
		if (Seg(45))
		{
			WatchPiers(0);
			if (tt == 0) Check("loadedNotFoundAtOnce", PiersShow(0) && LaterShow(1) && PicturesChanged() == 0, Saved13() .. "; changed:" .. diff13);
			if (tt == 44) Check("loadedStillNotFound", !badTics && !lh.found && !lh.saidFound && saidOnce == 0 && saidMore == 0 && PicturesChanged() == 0 && Institute() && lh.Consistent(), Saved13() .. "; changed:" .. diff13);
		}
		if (At()) AtPierD(mo);
		if (Seg(45)) WatchPiers(0);
		if (At()) Check("loadedPierDStillBare", !badTics, Saved13());
		AwayAndBack(mo, "loaded");
		if (At()) Check("loadedThenFoundOnce", PiersShow(1) && LaterShow(1) && lh.found == (BY_A | BY_D) && saidOnce == 1 && saidMore == 0 && Institute() && lh.Consistent(), Saved13());
		// room A NOW: "Fifty years on it hangs", once; the last fight NOW comes (taken away as it comes)
		if (At()) Pose(mo, 320, 800, 90);
		if (Seg(80) && tt == 79) Check("loadedFiftyYearsOnOnce", saidFifty == 1 && saidOnce == 1 && saidMore == 0 && CZ(464, 920) == 112, Saved13());
		if (At()) { AtPierD(mo); badTics = 0; }
		if (Seg(45)) WatchPiers(1);
		if (At()) AtPierA(mo);
		if (Seg(140))
		{
			WatchPiers(1);
			if (tt == 20) { Check("foundBeforeTheSave", PiersShow(1) && lh.Consistent(), Saved13()); Pictures(pics); shots13 = Cam().shots; }
			if (tt == 139) Check("foundWhileHeStays", !badTics && PicturesChanged() == 0, Saved13() .. "; changed:" .. diff13);
		}
		// both doors taken down: what the second load has to bring back is gone
		if (At()) { PutBack(green); PutBack(blue); }
		if (Seg(4) && tt == 3) { Check("takenGoneBeforeTheLoad", PiersShow(0) && LaterShow(0) && !lh.found, Saved13()); PartDone(); }
	}
	// loaded: the save made BEFORE once it was found
	void FoundLoadedAfter(Actor mo, AjarLeftHanging lh)
	{
		if (Seg(45))
		{
			WatchPiers(1);
			if (tt == 0) Check("loadedFoundAtOnce", PiersShow(1) && LaterShow(1) && PicturesChanged() == 0, Saved13() .. "; changed:" .. diff13);
			if (tt == 44) Check("loadedStillFound", !badTics && lh.found == (BY_A | BY_D) && saidOnce + saidFifty + saidMore == 0 && PicturesChanged() == 0 && Institute() && lh.Consistent(), Saved13() .. "; changed:" .. diff13);
		}
		if (At()) AtPierD(mo);
		if (Seg(45)) WatchPiers(1);
		AwayAndBack(mo, "foundLoaded");
		if (At()) Pose(mo, 320, 800, 90);
		if (Seg(80)) WatchPiers(1);
		if (At()) { AtPierA(mo); }
		if (Seg(10) && tt == 9)
			Check("nothingASecondTime", !badTics && saidOnce + saidFifty + saidMore == 0 && monstersCame == 0 && shots13 == 1 && Cam().shots == 1 && !lh.clickAt && lh.Consistent(),
				Saved13() .. String.Format("; monsters come since the load %d", monstersCame));
		if (At()) PutBack(green);
		if (Seg(3) && tt == 2) Check("greenTakenPierAGoneDStays", ShowsBy(BY_A, 0) && ShowsBy(BY_D, 1) && lh.found == BY_D && saidOnce + saidMore == 0, Saved13());
		if (At()) PutBack(blue);
		if (Seg(3) && tt == 2) { Check("blueTakenAllGone", PiersShow(0) && LaterShow(0) && !lh.found && Institute() && lh.Consistent(), Saved13()); Done(); }
	}

	// MODE=9: the views. Each 70 tics; a view through the tour's eye (AjarTourCam24) where the eye is not his
	AjarTourCam24 eyeCam;
	LoopFigure fig;
	LoopPack pack;
	void Eye(Actor mo, string what, double x, double y, double z, double ang, double pitch = 0, double fov = 90)
	{
		if (!eyeCam) eyeCam = AjarTourCam24(Actor.Spawn("AjarTourCam24", (x, y, z)));
		eyeCam.SetOrigin((x, y, z), false);
		eyeCam.angle = ang;
		eyeCam.pitch = pitch;
		eyeCam.ClearInterpolation();
		eyeCam.CameraFOV = fov;                // (the eye's own: a camera not his body draws at its CameraFOV)
		mo.player.camera = eyeCam;
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void EyeOff(Actor mo) { mo.player.camera = mo; }
	void Pieces(bool shown) { let it = ThinkerIterator.Create("AjarCamPart"); Actor a; while (a = Actor(it.Next())) a.bInvisible = !shown; }
	// the stand-in for him at pier D's mouth: the title scene's marine, facing the frame; with the door under its arm
	// (`carry`) or the door hung
	void Stand(Actor mo, double x, double y, double ang, bool carry)
	{
		if (!fig) { fig = LoopFigure(Actor.Spawn("LoopFigure", (x, y, FloorAt((x, y))))); fig.translation = mo.translation; }
		fig.SetOrigin((x, y, FloorAt((x, y))), false);
		fig.angle = ang;
		fig.ClearInterpolation();
		if (!pack) pack = LoopPack(Actor.Spawn("LoopPack", fig.pos));
		pack.bInvisible = !carry;
		pack.SetOrigin((fig.pos.xy + Actor.AngleToVector(fig.angle + 90, AjarLoop.PACK_SIDE), fig.pos.z + 3), false);
		pack.angle = fig.angle + 90;
		pack.ClearInterpolation();
	}
	bool freeze;
	void CameraViews(Actor mo)
	{
		let l = LH();
		double gz = FloorAt((CAM_X, CAM_Y + B2));
		double lensA = Cam() ? Cam().angle : 230;
		if (freeze && l.flash) l.flash.litAge = 0;
		if (Seg(15)) {}
		if (At()) { mo.bInvisible = true; mo.player.cheats |= CF_NOTARGET; }
		// before the click
		if (At()) View(mo, "the lobby NOW before the click: the photograph by the painting, there from the first tic", 300, 320, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "yard B BEFORE from his walk (pier E to pier D, at y 0): the camera ahead, left of his way", 1792, 40 + B2, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "the camera from his walk, turned to it (from (1792, -80))", 1792, -80 + B2, VectorAngle(CAM_X - 1792, CAM_Y + 80));
		if (Seg(69)) {}
		if (At()) Eye(mo, "the camera close, from its lens side (south-west)", CAM_X - 62, CAM_Y - 70 + B2, gz + 52, VectorAngle(62, 70), 8);
		if (Seg(69)) {}
		if (At()) Eye(mo, "the camera close, from its left (south-east)", CAM_X + 60, CAM_Y - 62 + B2, gz + 50, VectorAngle(-60, 62), 8);
		if (Seg(69)) {}
		if (At()) Eye(mo, "the camera close, from behind (north-east): the cloth", CAM_X + 70, CAM_Y + 66 + B2, gz + 56, VectorAngle(-70, -66), 10);
		if (Seg(69)) {}
		if (At()) Eye(mo, "the camera close, from its right (north-west), low: the legs on the ground", CAM_X - 58, CAM_Y + 64 + B2, gz + 30, VectorAngle(58, -64), -4);
		if (Seg(69)) {}
		// the photograph's source: from the lens, the pieces hidden, the marine at the mouth with the door under its arm,
		// then with the door hung (GREEN in 144, he NOW out of the way: no click; the views' click is made by hand below)
		if (At()) { Pose(mo, 300, 200, 90); Pieces(false); Stand(mo, 1810, -470 + B2, 262, true); Eye(mo, "the photograph's source: from the lens, the marine at pier D's mouth, the door under its arm", CAM_X + 1, CAM_Y + B2 + 1, gz + 56, VectorAngle(1806 - CAM_X, -490 - CAM_Y), 5, 48); }
		if (Seg(69)) {}
		if (At()) { Stand(mo, 1772, -466 + B2, 262, false); ScriptHang(green, 144); h.carried = null; }
		if (At()) Eye(mo, "the photograph's source: from the lens, the marine at pier D's mouth, GREEN hung (the words said)", CAM_X + 1, CAM_Y + B2 + 1, gz + 56, VectorAngle(1800 - CAM_X, -490 - CAM_Y), 5, 48);
		if (Seg(68)) {}
		if (At()) { h.said = ""; Eye(mo, "the photograph's source: from the lens, the marine at pier D's mouth, GREEN hung", CAM_X + 1, CAM_Y + B2 + 1, gz + 56, VectorAngle(1800 - CAM_X, -490 - CAM_Y), 5, 48); }
		if (Seg(69)) {}
		// the flash, held at its first tic: from behind the camera over it, and from his place at the mouth
		if (At()) { Pieces(true); Check("noClickWhileNow", !l.clicked && !l.clickAt, CamSaid()); l.clicked = true; l.clickedAt = level.maptime;
			if (Cam()) l.flash = Cam().Flash(); freeze = true;
			Eye(mo, "the flash (held at its first tic), from behind the camera: the pier and the marine lit", CAM_X + 70, CAM_Y + 66 + B2, gz + 64, VectorAngle(1792 - CAM_X - 70, -500 - CAM_Y - 66), 6); }
		if (Seg(69)) {}
		if (At()) { freeze = false; if (l.flash) l.flash.Destroy(); }
		if (At()) Eye(mo, "the same without the flash", CAM_X + 70, CAM_Y + 66 + B2, gz + 64, VectorAngle(1792 - CAM_X - 70, -500 - CAM_Y - 66), 6);
		if (Seg(68)) {}
		if (At()) { if (Cam()) l.flash = Cam().Flash(); freeze = true; EyeOff(mo); fig.bInvisible = true; View(mo, "the flash (held at its first tic), from his place at the mouth: the pier lit from behind him", 1792, -440 + B2, 270); }
		if (Seg(69)) {}
		if (At()) { freeze = false; if (l.flash) l.flash.Destroy(); }
		if (At()) View(mo, "the same without the flash", 1792, -440 + B2, 270);
		if (Seg(68)) {}
		if (At()) { if (Cam()) l.flash = Cam().Flash(); freeze = true;
			Eye(mo, "the flash (held at its first tic) seen from the pier's side: the flare at the lens", CAM_X - 100, CAM_Y - 110 + B2, gz + 48, VectorAngle(100, 110), 0); }
		if (Seg(69)) {}
		if (At()) { freeze = false; if (l.flash) l.flash.Destroy(); EyeOff(mo); }
		// after the click: the lobby THEN and NOW
		if (At()) View(mo, "the lobby NOW after the click: the photograph by the painting, from the middle", 300, 320, 180);
		if (Seg(68)) {}
		if (At()) View(mo, "the lobby NOW: the photograph from 120 (the card NOT STAFF. WHO?)", 120, 320, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the lobby THEN after the click: the photograph bare, by the painting, as before it", 300, 320 + OFF, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the lobby THEN: the photograph from 120", 120, 320 + OFF, 180);
		if (Seg(69)) {}
		if (At()) { Console.Printf("AJARTEST leftHangingViews=%d", viewN); Done(); }
	}
}

class AjarTourCam24 : Actor        // the tour's eye (MODE=5): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
