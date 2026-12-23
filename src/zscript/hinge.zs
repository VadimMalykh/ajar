// The hinge lab (map HINGE, tools/map_hinge.py; PLAN.md, "The hinge lab: what it has to show" and "The hinge lab (built
// 2026-12-05)"), for MAP27 "Vacant Possession": Doom's own doors as carried doors on the eve, and their old selves
// AFTER. The tests: hingetest.zs (MAP=HINGE MODE=n tools/smoke.sh).
//
// The two times are then.zs's: AFTER (Doom's time) is its THEN (T_THEN, NOW + the shift: ids + 20), the eve (ten
// years earlier) its BEFORE (T_BEFORE, NOW + twice the shift: ids + 40). Here they are called EVE and AFTER.
//
// A hinge door is an AjarDoor with args[1] HINGE (13; ajar.zs AjarDoor.HINGE): args[0] its far side's line id in NOW's
// numbering (300 + n: its own doorway's face toward its own room, + 20 AFTER, + 40 on the eve), n its number. It is
// a colour door to then.zs (AjarHandler.Placed): it opens onto its far side at the time of the frame it hangs in, and
// hung on the eve it leaves an old self AFTER in the same frame (OldHang, OldUnhang, OldRefuses as they are). What is
// its own here (hooks in ajar.zs, each asking AjarHinge.Is, which is false for every other door):
//   * its look (Show: ShowDoor): id's door texture with Ajar's brass numeral (TEXTURES, tools/gfx_hinge.py), leaning
//     at its full size, hung as any leaf (leaf.zs scales it to the opening); the far face shows it shut (AJHBn); in the
//     hand AJHHn. MAP27 on the eve, unless built with AJAR_LOOK27=0 (Institute()): the Institute's ordinary colour
//     door, drawn as MAP26's wide doors, one ordinary leaf (leaning AJD<colour> at its own size, in the hand
//     AJDR<colour>, hung scaled to the opening, the far face AJHIBn). Its old self AFTER in a hinge doorway is not
//     drawn (the Doom door is) and is out of the blockmap (no USE meets it); in a frame of Ajar's it is drawn.
//   * its name ("No. n"; MAP27's colour doors by their colour: Name) and a doorway of another width (Refuses: "The No. 1
//     door is 128 wide, and this frame 64."; MAP27: "The BLUE door is 128 wide, and this frame 64.").
// The doorways (Sync, each tic):
//   * On the eve a door hung in its own doorway makes the plain doorway it is: no portal on either face (else the
//     door sector, 32 deep, would be skipped). Any other door there, or none: Ajar's Link, as in any frame.
//   * AFTER each doorway is what the eve left there (the old self in its frame, OldHang):
//     DOOM_OWN  the door's old self in its own doorway: id's door as it stands (both faces' own Doom specials, no
//               portal, the door sector Doom's).
//     MOVED     another hinge door's old self: the doorway's own Doom door (its special, its lock: the lock stays with
//               the doorway) leads, while it is open at all, onto the moved door's own room: a portal from this face
//               to that door's far face and back, off while the door is shut (the door sector, the face's back, stops
//               bodies as any Doom door's; 2026-12-08, Vadim's "issues with how this door opens and closes": until then
//               the portal came on only at OPEN, and the view under the rising door jumped). Its face the moved door's,
//               its upper scaled to show the whole picture where that is taller than the opening (FitTop).
//               USE at the face while the door is open under OPEN is given to its special here (MovedUse: a portal
//               line gets no USE), so that it turns as id's door does. The far
//               face, from its own room, has the doorway's Door_Raise (or locked raise) on it, by tag, for USE and for
//               a monster that walks into it, and is the moved door as that side's Doom door: where the sector behind
//               it is free (Free: not the live Doom door of a hinge doorway; the night room's door's stub, the leaves',
//               a doorway's own door sector while its doorway is sealed, empty or held), that sector is a slave of
//               doorway j's door sector (Slave): the door's face on its upper, its ceiling as open as the master's each
//               tic, the door's sounds played there too, the portal on while it is open; a body under it sends the
//               master up again, as a Doom door that meets one. Where it is not free (MAP27: the Flip's GREEN side,
//               doorway 1's far face, while doorway 1 is a live Doom door), as before: the moved door shut as a still
//               mid texture until doorway j is OPEN high, the sector behind held open while it is.
//     OLD_AJAR  an old self of Ajar's colour door: standing open onto its far side (Link), the door sector held open.
//     FOUND     a hinge door hung AFTER, not old, in its own doorway: plain, held open (none in the lab since the
//               found door is Ajar's narrow RED, 2026-12-05; kept for the level).
//     SEALED    nothing: boarded up for good (AJHSEAL), from both rooms where its own door hangs nowhere AFTER.
// The found door (the session's change of 2026-12-05: a narrow door of Ajar's make, not a hinge door): RED, hung AFTER
// from the first tic in frame 124 (cut into id's closet 129), its twin on the eve (144) empty, which refuses any other
// door while it hangs AFTER (then.zs OldRefuses). The door refuses every other frame at both times (Refuses: "a found
// door goes where it was found"). Its first taking says FOUND's first line, its hanging on the eve in the twin its
// second (for ten years). Hung on the eve, its old self AFTER is then.zs's (OldHang: rusted). Nothing else of found.zs
// serves: that file's door is tied to a room of goes (AjarTimeHandler) and to forty years.
// The ten-year door's frame is narrow (64): a door wider than that in the hand (a hinge door, GREEN) does not go
// through it, at either time, either way (Narrow: the frame's lines block the player, as a squeeze does, ajar.zs
// Squeeze); empty hands and a narrow door pass, and monsters as before.
// Music: then.zs and classic.zs play by time; AFTER's piece is the house's own (SetThenMusic("D_ROMER2"); MAP27's house
// on Refueling Base plays it too, by place: tools/map_vacant.py MUSIC).
//
// MAP27 "Vacant Possession" (tools/map_vacant.py, map27.zs) is built on this handler (Vacant(): the map's name), on
// Refueling Base (Doom II's MAP10) since 2026-12-05. There doors 1 to 3 are id's 44, 65 and 162 (doorways 131-133
// AFTER, 151-153 on the eve), the store's, the south-east hall's and the exit's, id's BIGDOOR4, BIGDOOR4 and BIGDOOR1
// by name with no numeral (Look 7, 8, 9: AJH7.., AJHH7.., AJHB7.., tools/gfx_hinge.py), and door 4 is the night room's
// door: id's BIGDOOR6 by name with no numeral (Look 5: AJH5, AJHH5, AJHB5), its far side the night room's west end (324
// AFTER, 344 on the eve), with no doorway of its own (FrameId(4, t) is no line: every doorway step below passes it
// by). Door 5 is The Chasm's door: id's BIGDOOR3 by name with no numeral (Look 6: AJH6, AJHH6, AJHB6), its far side
// where id's blue door 179 of MAP24 stood (325 AFTER, 345 on the eve), no doorway of its own either. The Chasm's far
// doorway (DK_A, DK_E) is a frame of Ajar's, 128 wide, boarded up AFTER while empty (FarDoorway). No numeral and no
// plate anywhere in MAP27 (the lab's looks 1 to 4 and its plates are the lab's). On the eve (unless built with
// AJAR_LOOK27=0) doors 1, 2, 3 and the night room's are the Institute's ordinary colour doors, GREEN, PINK, YELLOW and
// VIOLET, and so named (Institute, Colour, Name); AFTER they are id's.
//
// The flip lab (PLAN.md, "The flip lab (built 2026-12-06)"; tools/map_hinge.py FLIP_*): the Flip door, hinge door FLIP
// (6), a wide door with two far sides, ORANGE (its first: line FAR0 + FLIP_A, + 20 AFTER, + 40 on the eve) and TEAL (its
// second: FAR0 + FLIP_B ...). The rule (Vadim's, 2026-11-15): hung (a plain hang or a swap), it opens onto the side that
// is next (flipNext, the first at the level's start), and the other becomes next; taken down, nothing changes; while it
// hangs, nothing changes (FlipHang, called by AjarHandler.Hang before FarAt). Its far side is then that side's copy at
// the frame's time (then.zs FarAt, FarCopy by its ownFar), and hung on the eve its old self AFTER opens onto the same
// side AFTER (then.zs OldHang; in a hinge doorway Sync's MOVED, FlipFaces). The side it does not open onto is a wall at
// its far face at both times: the Flip seen shut in that side's colour (AJFSn on the eve, AJFOn AFTER, ten years on).
// Its look (ShowFlip, Hand, Back): leaning and in the hand the leaf halved ORANGE and TEAL with a brass pointer on the
// half that comes next (AJFA, AJFB); hung, the side's colour with a tab of the other (AJFC, AJFD); its old self AFTER
// the same ten years old (AJFE, AJFG); as a Doom door AFTER (MOVED) AJFQn on its face, AJFOn at its far face. Its name
// "FLIP"; its line when hung (SaysFlip) says what it opens onto now and what next time.
// MAP27, the second version's stage (a) (PLAN.md, "MAP27, the second version, stage (a): the Flip door, doorway 2
// walled", 2026-12-07): the Flip in place of GREEN and PINK. Its two sides there are doorway 1's far face (the store:
// FlipA() 1, line 301 + 20 t) and doorway 2's (the south-east hall: FlipB() 2, 302 + 20 t; doorway 2's frame face is a
// wall now, map_vacant.py), named GREEN and PINK (FlipName), its pictures and faces MAP27's own (FlipSprite, FlipTex:
// tools/gfx_hinge.py make_flip's second set). Doors 1 and 2 are no more there, so doorways 1 and 2's far faces are the
// Flip's alone (FlipFaces; AfterFarFace passes them by), and doorway 1's door sector behind the store's side is held
// open AFTER while that side is a way (AfterSector, as it was for door 1's own far face).
// The switch "stands open" (standOpen, a bit per door number; 0 in every level, set only by the flip lab's tenant
// tests, hingetest.zs MODE 15 and 16): a wide door's old self so marked stands open AFTER for good, from both ends: its
// doorway's door sector held open, no Doom special on either face, the portal (MOVED) always on.

class AjarHinge : EventHandler
{
	const DOORS = 5;               // (5: MAP27's The Chasm's door, no doorway of its own; HINGE has 1 to 4)
	const HINGE = 13;              // AjarDoor.HINGE
	const FRAME0 = 110;            // door n's doorway: frame 110 + n (+ 20 AFTER, + 40 the eve)
	const FAR0 = 300;              // door n's far side: 300 + n (+ 20 AFTER, + 40 the eve)
	const THEN_ID = 20;
	const EVE = AjarThen.T_BEFORE;
	const AFTER = AjarThen.T_THEN;
	const FOUND_A = 124;           // the found door's frame AFTER (map_hinge.FOUND_FRAME + 20), and on the eve
	const FOUND_E = 144;
	const FOUND_COLOUR = 1;        // RED
	const TEN_A = 121;             // the ten-year door's frame AFTER, and on the eve
	const TEN_E = 141;
	const GATE_LINE = 953;         // MAP27 (2026-12-16): the found room's gate's line AFTER, FR's side (tools/map_vacant.py
	                               // secret_room): no wide door through it either way (Narrow), so the secret night room's
	                               // own door (BLUE, 128) stays in the room behind it. The lab's gate has no such line.
	const OPEN = 56;               // a Doom door this far open is walked through (the player's height); (since 2026-12-08 a
	                               // MOVED doorway's portal is on while its door is open at all: only a far face whose sector
	                               // is not free still waits for OPEN)
	const SND_CEILING = 2;         // a sector's sound channel: its ceiling (CHAN_CEILING, as a Doom door's sequence)
	const SEAL = "AJHSEAL";
	const AFTER_TAG = 10900;       // + n: door n's door sector AFTER (map_hinge.AFTER_TAG)
	const AFTER_MUSIC = "D_ROMER2";
	const QUIET = 350;
	const FLIP = 6;                // the Flip door's number (tools/map_hinge.py FLIP_N)
	const FLIP_A = 6;              // (its first side's line id - FAR0) % THEN_ID: ORANGE (the flip lab; FlipA(): MAP27's 1)
	const FLIP_B = 7;              // ... its second's: TEAL (FlipB(): MAP27's 2)
	enum EState { S_NONE, S_DOOM_OWN, S_MOVED, S_OLD_AJAR, S_FOUND, S_LIVE, S_SEALED };
	static const string stateNames[] = { "none", "DOOM_OWN", "MOVED", "OLD_AJAR", "FOUND", "LIVE", "SEALED" };

	bool ready;
	AjarHandler h;
	AjarThen when;
	// the AFTER faces' own specials, by line index (AjarDoomNote things, read at load)
	Array<int> noteLine, noteSp, noteA1, noteA2, noteA3, noteAct;
	Array<int> afterState, afterOwner;     // per door n (index n): its doorway's state AFTER, and whose door is there
	Array<int> gateOn;                     // per doorway n AFTER (MOVED): its portal on
	Array<string> faceTop;                 // per door n: the AFTER frame face's own upper texture (id's door)
	int musicSet;
	int foundTakenSays, foundHungSays, foundRefuseSays, narrowSays;     // (the tests)
	int narrowSaidAt[NARROWS];       // per line of NarrowLine
	bool foundTook, foundHad, foundAsFound, foundKnown;
	int afterSaidAt, afterSays;
	int syncs;                             // (the tests) line changes made by Sync
	int leaves;                            // MAP27: AJAR_LOOK27 as built (1: the Institute's colour doors on the eve, -1: 0, the
	                                       // lab's first take; Institute())
	bool handEve;                          // the player is on the eve (Hand: the picture in the hand)
	int flipNext;                          // the Flip: the side it opens onto when next hung (0: never hung, the first)
	int flipLast;                          // ... the side it opened onto at its last hang (0: never hung)
	int flipHangs, flipSays;               // (the tests) its hangs, its lines
	bool flipReady;                        // its second side's far face on the eve walled (once, the first tic)
	bool hasFlip;                          // the level has the Flip (the flip lab; MAP27 since its second version's stage (a))
	int standOpen;                         // the switch "stands open": bit n for door n (0 everywhere; the tests set it)
	// the slaves (Slave): per far face line that has been one, its index, the doorway it follows (0: none now), followed
	// this tic, its sector's ceiling when first made one (given back when it is free and no slave), the master's ceiling
	// and its way last tic (1 up, -1 down, 0 still)
	Array<int> slaveLine, slaveOf;
	Array<bool> slaveLive;
	Array<double> slaveBase, slaveMZ;
	Array<int> slaveMD;
	Array<int> slaveSndTic, slaveSndDir, slaveSndSec;     // (the tests) the door's sounds played at a slave: tic, 1 open / -1 close, sector
	int slaveBounces;                                      // (the tests) masters sent up again by a body under a slave
	Array<int> standWas;                   // per doorway n AFTER: it stood open by the switch last tic

	static AjarHinge Get() { return AjarHinge(EventHandler.Find("AjarHinge")); }

	// --- what the hooks in ajar.zs ask ------------------------------------------------------------------
	clearscope static bool IsHinge(AjarDoor d)
	{
		return d && (d.args[1] == HINGE || (d.args[1] == AjarDoor.OLD && d.oldOf && d.oldOf.args[1] == HINGE));
	}
	clearscope static int Num(AjarDoor d)
	{
		if (!d) return 0;
		if (d.args[1] == AjarDoor.OLD) d = d.oldOf;
		if (!d || d.args[1] != HINGE) return 0;
		int far = d.ownFar ? d.ownFar : d.args[0];
		if (far > FAR0 && ((far - FAR0) % THEN_ID == FlipA() || (far - FAR0) % THEN_ID == FlipB())) return FLIP;     // (the flip lab; MAP27)
		if (far > FAR0 && LeafK((far - FAR0) % THEN_ID)) return (far - FAR0) % THEN_ID;                        // (the gate lab)
		return far > FAR0 ? clamp((far - FAR0) % THEN_ID, 0, DOORS) : 0;
	}

	// --- the Flip door (the flip lab) ------------------------------------------------------------------------------
	clearscope static bool IsFlip(AjarDoor d) { return d && d.args[1] == HINGE && Num(d) == FLIP; }
	// the side (1 ORANGE, 2 TEAL) the Flip opens onto (hung; carried or leaning: the side it last opened onto, or the
	// first), or its old self AFTER (by its own far side)
	clearscope static int FlipSide(AjarDoor d)
	{
		if (!d) return 0;
		int far = Aged(d) ? d.args[0] : (d.ownFar ? d.ownFar : d.args[0]);
		return far > FAR0 && (far - FAR0) % THEN_ID == FlipB() ? 2 : 1;
	}
	clearscope static bool Aged(AjarDoor d) { return d && d.args[1] == 12; }      // (AjarDoor.IsOld, clearscope)
	// the level's Flip: its sides' numbers (FAR0 + n), their names, its pictures (the flip lab's, or MAP27's: the head
	// of this file)
	clearscope static int FlipA() { return Vacant() ? 1 : FLIP_A; }
	clearscope static int FlipB() { return Vacant() ? 2 : FLIP_B; }
	clearscope static string FlipName(int k) { if (Vacant()) return k == 2 ? "PINK" : k == 1 ? "GREEN" : ""; return k == 2 ? "TEAL" : k == 1 ? "ORANGE" : ""; }
	clearscope static int FlipFar(int side, int t) { return FAR0 + (side == 2 ? FlipB() : FlipA()) + THEN_ID * t; }
	// a face's texture of the side (AJFS: shut on the eve, AJFO: AFTER, AJFQ: a Doom door's face AFTER): the lab's 1, 2;
	// MAP27's 3, 4 (gfx_hinge.py)
	clearscope static string FlipTex(string base, int side) { return String.Format("%s%d", base, Vacant() ? side + 2 : side); }
	// its sprite: kind 0 leaning or in the hand (side: the one next), 1 hung, 2 its old self AFTER (side: its side)
	clearscope static name FlipSprite(int kind, int side)
	{
		static const name lab[] = { 'AJFA', 'AJFB', 'AJFC', 'AJFD', 'AJFE', 'AJFG' };
		static const name vacant[] = { 'AJFH', 'AJFI', 'AJFK', 'AJFV', 'AJFW', 'AJFX' };
		int i = clamp(kind, 0, 2) * 2 + (side == 2 ? 1 : 0);
		return Vacant() ? vacant[i] : lab[i];
	}
	clearscope int Next() { return flipNext ? flipNext : Vacant() ? 2 : 1; }      // (MAP27 since the gate as a loop, 2026-12-21: hung on the eve from the first tic, onto PINK)
	clearscope static int NextOf() { let me = AjarHinge(EventHandler.Find("AjarHinge")); return me ? me.Next() : 1; }
	// AjarHandler.Hang, before it asks where the door opens (FarAt): the Flip turns to its next side
	static void FlipHang(AjarDoor d)
	{
		if (!IsFlip(d)) return;
		let me = Get();
		if (!me) return;
		int side = me.Next();
		d.ownFar = FlipFar(side, 0);
		d.args[0] = d.ownFar;
		me.flipLast = side;
		me.flipNext = 3 - side;
		me.flipHangs++;
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info flip hung: opens onto %s, next %s (hang %d)", FlipName(side), FlipName(3 - side), me.flipHangs);
	}
	// AjarHandler.SayHung: the Flip's line, what it opens onto now and what next time
	static bool SaysFlip(AjarHandler h, AjarDoor d, AjarDoor old)
	{
		if (!IsFlip(d) || !h) return false;
		let me = Get();
		int side = FlipSide(d);
		string now = FlipName(side), nxt = FlipName(3 - side);
		if (old) h.Say(String.Format("You swap the %s door for the FLIP one.\nIt opens onto %s; hung again, onto %s.", old.Label(), now, nxt));
		else h.Say(String.Format("The FLIP door opens onto %s.\nHung again, it will open onto %s.", now, nxt));
		if (me) me.flipSays++;
		return true;
	}
	static void ShowFlip(AjarDoor d)
	{
		d.A_RemoveLight('glow');
		d.glowR = 0;
		if (d.IsOld() && d.frame && Doorway(d.frame.args[0]))
		{
			// AFTER in a hinge doorway: the Doom door is what is seen (its upper AJFOn), and USE is the Doom door's
			d.bInvisible = true;
			if (!d.bNoBlockmap) d.A_ChangeLinkFlags(1);
			return;
		}
		if (d.bNoBlockmap) d.A_ChangeLinkFlags(0);
		int side = FlipSide(d);
		name spr = d.IsOld() ? FlipSprite(2, side) : d.frame ? FlipSprite(1, side) : FlipSprite(0, NextOf());
		d.sprite = Actor.GetSpriteIndex(spr);
		if (!d.frame) d.Scale = (1, 1);           // leaning: the ordinary leaf at its own size (hung: leaf.zs to the opening)
		d.bInvisible = false;
	}
	// switch "stands open"
	bool StandsOpen(int m) { return m >= 1 && m <= 30 && (standOpen & (1 << m)) != 0; }
	bool StandsOpenAt(int n) { int st = afterState[n], m = afterOwner[n]; return (st == S_DOOM_OWN && StandsOpen(n)) || (st == S_MOVED && StandsOpen(m)); }
	clearscope static bool Vacant() { return level.mapname ~== "MAP27"; }
	// the lab and MAP27 have no NOW (the AjarThen thing's own time is void): then.zs makes no stand-in or old corpse
	// there for a monster AFTER (its THEN), which would stand in the void (MAP27's id's monsters, 2026-12-05)
	clearscope static bool NoNow() { return Vacant() || level.mapname ~== "HINGE"; }
	const NIGHT_DOOR = 4;          // MAP27: the night room's door
	const CHASM_DOOR = 5;          // MAP27: The Chasm's door (its far side where id's blue door 179 of MAP24 stood)
	const DK_A = 125;              // MAP27: The Chasm's far doorway (an empty frame AFTER is boarded up: Sync), AFTER
	const DK_E = 145;              // ... and on the eve
	// door n's look: its pictures AJHn (MAP27's doors 1 to 3: 7 to 9; door 4, the night room's door: 5; door 5, The
	// Chasm's: 6)
	clearscope static int Look(int n)
	{
		if (!Vacant()) return n;
		return n == NIGHT_DOOR ? 5 : n == CHASM_DOOR ? 6 : n >= 1 && n <= 3 ? n + 6 : n;
	}
	// its name in what the player reads: "No. n"; MAP27's colour doors (Institute) by their colour, as a door is named in
	// every level ("The BLUE door is 128 wide, and this frame 64."), the night room's door too (VIOLET: "You swap the
	// BLUE door for the VIOLET one."); The Chasm's door "Chasm's". The wide doors never leave the eve: in the hand they
	// are always the eve's, and so named.
	clearscope static string Name(AjarDoor d)
	{
		int n = Num(d);
		if (n == FLIP) return "FLIP";
		if (LeafK(n)) return LeafK(n) == 1 ? "gate's left" : LeafK(n) == 2 ? "gate's middle" : "gate's right";     // (the gate lab)
		if (Institute(n)) return AjarDoor.names[Colour(n)];
		return Look(n) == 5 ? "night room's" : Look(n) == 6 ? "Chasm's" : String.Format("No. %d", n);
	}
	// MAP27 (PLAN.md, "MAP27: the eve's doors are the Institute's ordinary doors"), unless built with AJAR_LOOK27=0
	// (tools/look27.py: the eve's sector 95's user_look27 is 1): on the eve doors 1, 2, 3 and the night room's are the
	// Institute's ordinary colour doors, BLUE, GREEN, YELLOW, VIOLET (Colour; RED is the level's found door), drawn as
	// MAP26 draws its wide doors: the one ordinary leaf, leaning at its own size (AJD<colour>, scale 1, 64 by 96), the
	// ordinary picture in the hand (AJDR<colour>), hung as wide and as high as the opening (leaf.zs), seen shut the leaf
	// scaled to the face (tools/gfx_hinge.py: AJHIB<look>); no numeral. To the rules they are still 128 wide (Wide,
	// DoorWide). AFTER, and The Chasm's door at both times, id's as ever. The far face's picture
	// (Back) is seen on the eve only: AFTER every far face is drawn each tic by AfterFarFace (Face, id's). The HINGE lab
	// and a MAP27 built with AJAR_LOOK27=0: id's at both times.
	clearscope static bool Institute(int n)
	{
		if (!Vacant() || n < 1 || Look(n) == 6 || LeafK(n)) return false;      // (the gate's leaves: id's at both times)
		let me = AjarHinge(EventHandler.Find("AjarHinge"));
		return (me && me.leaves ? me.leaves : BuiltLeaves()) > 0;
	}
	// door n's colour on the eve (Institute), by its look: MAP27's 1 GREEN (the store's), 2 PINK (the hall's), 3 YELLOW
	// (the exit's), the night room's VIOLET (gfx_hinge.EVE_COLOUR)
	clearscope static int Colour(int n) { static const int c[] = { 0, 2, 3, 4, 0, 5, 0, 3, 6, 4 }; return c[clamp(Look(n), 0, 9)]; }
	// what the build says (before WorldLoaded has read it: the doors are first shown as the level loads): 1, the
	// Institute's look; -1, none (AJAR_LOOK27=0: no sector has user_look27)
	clearscope static int BuiltLeaves()
	{
		int v = 0;
		for (int i = 0; i < level.sectors.Size(); i++) v = max(v, level.sectors[i].GetUDMFInt('user_look27'));
		return v ? v : -1;
	}
	clearscope static string Back(AjarDoor d) { int n = Num(d); if (LeafK(n)) return String.Format(OldLeaf(d) ? "AJGT%d" : "AJGS%d", LeafK(n)); if (n == FLIP) return FlipTex(Aged(d) ? "AJFO" : "AJFS", FlipSide(d)); return Institute(n) ? String.Format("AJHIB%d", Look(n)) : String.Format("AJHB%d", Look(n)); }
	clearscope static string Hand(AjarDoor d)
	{
		int n = Num(d);
		if (n == FLIP) return String.Format("%sA0", FlipSprite(0, NextOf()));
		if (LeafK(n)) return String.Format(OldLeaf(d) ? "AJGJ%d" : "AJGH%d", LeafK(n));      // (the gate lab; MAP27 AFTER the old age: OldLeaf)
		let me = AjarHinge(EventHandler.Find("AjarHinge"));
		return Institute(n) && me && me.handEve ? String.Format("AJDR%d", Colour(n)) : String.Format("AJHH%d", Look(n));
	}
	// the door's face where it is seen shut on a line (an upper of a Doom door, a far face): id's texture; the night
	// room's door AJHB5 (BIGDOOR6, 112 high, drawn 128 high: gfx_hinge.py)
	clearscope static string Face(int n)
	{
		static const string tex[] = { "", "BIGDOOR7", "BIGDOOR1", "BIGDOOR7", "BIGDOOR7", "AJHB5", "AJHB6", "BIGDOOR4", "BIGDOOR4", "BIGDOOR1" };
		if (LeafK(n)) return String.Format("AJGF%d", LeafK(n));      // (the gate lab)
		return tex[clamp(Look(n), 0, 9)];
	}
	// MAP27 (the gate as a loop): an old self of a gate's leaf (AFTER: the gate found hanging, FoundGate) shows the
	// leaves' old age, ten years on, rusted (tools/gfx_gate27.py: AJGK1..3; leaning AJGD, AJGI, AJGW A0; in the hand
	// AJGJ1..3; far side AJGT1..3; face AJGE1..3); every leaf itself, at either time, the new age (AJGL1..3 and so on)
	clearscope static bool OldLeaf(AjarDoor d) { return d && Vacant() && Aged(d) && LeafK(Num(d)); }
	clearscope static string OldFace(int n) { return String.Format("AJGE%d", LeafK(n)); }
	// door m's face AFTER in a doorway or at its far side: a leaf's old age; while the house AFTER is still (map27.zs
	// StillHouse), the Institute's colour doors' own; else id's
	static string FaceAfter(int m)
	{
		if (Vacant() && LeafK(m)) return OldFace(m);
		if (Map27.StillHouse() && Institute(m)) return String.Format("AJHIB%d", Look(m));
		return Face(m);
	}
	// doorway n's own door AFTER (its frame face's upper): id's; while the house is still, the eve's arch, or (own) its
	// colour door hung there
	string TopAfter(int n, bool own = false)
	{
		if (!Map27.StillHouse()) return faceTop[n];
		if (own) return FaceAfter(n);
		Line e = L(FrameId(n, EVE));
		return e ? TexMan.GetName(e.sidedef[0].GetTexture(Side.top)) : faceTop[n];
	}
	clearscope static double Wide(int n) { return 128; }
	clearscope static double Tall(int n) { int k = Look(n); return k == 2 || k == 9 ? 96 : k == 5 ? 112 : 128; }

	// Show: a hinge door, or an old self of one
	static void ShowDoor(AjarDoor d)
	{
		int n = Num(d);
		// (MAP27, the gate as a loop: the gate found hanging AFTER, its old age, is drawn: FoundGate, ShowLeaf)
		if (d.frame && RowOf(d.frame.args[0]) && Vacant() && d.IsOld() && LeafK(n)) { ShowLeaf(d); return; }
		// (MAP27 on the eve, 2026-12-23: a leaf of the gate hung in the row stands open at its jamb as in S, its new look,
		// exactly where its old self stands AFTER)
		if (d.frame && EveRow(d.frame.args[0]) && Vacant() && LeafK(n)) { ShowLeaf(d); return; }
		if (d.frame && RowOf(d.frame.args[0])) { RowLeaf(d); return; }      // (the gate lab, and any other door in the row: not drawn)
		if (n == FLIP) { ShowFlip(d); return; }       // (the flip lab)
		if (LeafK(n)) { ShowLeaf(d); return; }        // (the gate lab)
		static const name spr[] = { 'AJH1', 'AJH1', 'AJH2', 'AJH3', 'AJH4', 'AJH5', 'AJH6', 'AJH7', 'AJH8', 'AJH9' };
		static const name inst[] = { 'AJD1', 'AJD1', 'AJD2', 'AJD3', 'AJD4', 'AJD5', 'AJD6' };     // the ordinary leaf (Colour)
		d.A_RemoveLight('glow');
		d.glowR = 0;
		if (d.IsOld() && d.frame && Doorway(d.frame.args[0]))
		{
			// AFTER in a hinge doorway: the Doom door is what is seen, and USE is the Doom door's
			d.bInvisible = true;
			if (!d.bNoBlockmap) d.A_ChangeLinkFlags(1);
			return;
		}
		if (d.bNoBlockmap) d.A_ChangeLinkFlags(0);
		let th = AjarThen.Find();
		bool eve = th && th.TimeOf(d.pos.xy) == EVE;
		bool own = Institute(n) && (eve || Map27.StillHouse());      // MAP27's eve: the ordinary colour door, as MAP26's wide doors
		d.sprite = Actor.GetSpriteIndex(own ? inst[Colour(n)] : spr[Look(n)]);
		if (own)
		{
			// a colour door glows in its colour, as in every level (AjarDoor.Show: a new door's glow)
			d.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[Colour(n)], 80, 80, 0, (0, 0, 56));
			d.glowR = 80;
		}
		// leaning: id's door as big as it is; an ordinary leaf at its own size, as every door (hung: leaf.zs scales either
		// to the opening)
		if (!d.frame && own) d.Scale = (1, 1);
		else if (!d.frame) d.Scale = (Wide(n) / 64, Tall(n) / 96);
		d.bInvisible = false;
	}

	// a frame line id that is a hinge doorway's (at either time); 0 if not, else the door's number
	static int Doorway(int id)
	{
		for (int t = 1; t <= 2; t++)
		{
			int n = id - FRAME0 - THEN_ID * t;
			if (n >= 1 && n <= DOORS) return n;
		}
		return 0;
	}

	// UseFrame: a door of another width (the hinge lab only: no other map has this handler)
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		let me = Get();
		if (me && h && f && me.GateBusy(h, f, user)) return true;      // (the gate lab: nothing in or out while a body is in the opening)
		if (!me || !h || !h.carried || !f) return false;
		if (Vacant() && AjarOwnRack.RefusesFrame(h, f)) return true;     // BLUE: its own frame and no other (rack27.zs)
		// the found door: its own frame at either time, and no other
		if (IsFound(h.carried) && f.args[0] != FOUND_A && f.args[0] != FOUND_E)
		{
			me.foundRefuseSays++;
			h.Say("A found door goes where it was found.\nIt will not hang in this frame.");
			return true;
		}
		// MAP27, the gate as a loop (2026-12-21): the row's frames take the gate's leaves and no other door, at both times
		if (Vacant() && (f.args[0] == Map27.S_A || f.args[0] == Map27.S_E) && !LeafK(Num(h.carried)))
		{
			me.rowRefuseSays++;       // (Doom's part follows its door: the museum's way's frame S, the same)
			h.Say(String.Format("This frame was made for the doors found here.\nThe %s door will not hang in it.", h.carried.Label()));
			return true;
		}
		if (Vacant() && RowOf(f.args[0]) && !LeafK(Num(h.carried)))
		{
			me.rowRefuseSays++;
			h.Say(String.Format("This frame is the gate's.\nThe %s door will not hang in it.", h.carried.Label()));
			return true;
		}
		Line fl = h.FindLine(f.args[0]);
		if (!fl) return false;
		int fw = int(fl.delta.Length() + 0.5), dw = me.DoorWide(h.carried);
		if (abs(fw - dw) <= 1) return false;
		me.widthSays++;
		h.Say(String.Format("The %s door is %d wide, and this frame %d.\nIt will not hang in it.", h.carried.Label(), dw, fw));
		return true;
	}
	int widthSays, rowRefuseSays;
	static bool IsFound(AjarDoor d) { return d && d.args[1] == FOUND_COLOUR && !d.IsOld(); }
	int DoorWide(AjarDoor d)
	{
		if (!d || d.IsClocked() || d.IsPair() || d.IsStray()) return 64;
		int far = h.FarCopy(d, EVE);
		if (!far) far = h.FarCopy(d, AFTER);
		Line l = far ? h.FindLine(far) : null;
		return l ? int(l.delta.Length() + 0.5) : 64;
	}

	// --- load --------------------------------------------------------------------------------------------
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		let it = ThinkerIterator.Create("AjarDoomNote");
		AjarDoomNote nt;
		while (nt = AjarDoomNote(it.Next()))
		{
			Line l = level.lines[nt.args[0]];
			l.special = nt.args[1];
			l.args[0] = nt.args[1] == 130 ? nt.tid : 0;
			l.args[1] = nt.args[1] == 130 ? 0 : nt.args[2];
			l.args[2] = nt.args[1] == 130 ? 0 : nt.args[3];
			l.args[3] = nt.args[1] == 130 ? 0 : nt.args[4];
			l.args[4] = 0;
			noteLine.Push(l.Index()); noteSp.Push(l.special); noteA1.Push(l.args[1]); noteA2.Push(l.args[2]); noteA3.Push(l.args[3]);
			noteAct.Push(l.activation);
		}
		if (Vacant()) leaves = BuiltLeaves();
		afterState.Resize(DOORS + 1); afterOwner.Resize(DOORS + 1); gateOn.Resize(DOORS + 1); faceTop.Resize(DOORS + 1); standWas.Resize(DOORS + 1);
		for (int n = 1; n <= DOORS; n++)
		{
			Line f = L(FrameId(n, AFTER));
			faceTop[n] = f ? TexMan.GetName(f.sidedef[0].GetTexture(Side.top)) : "";
			gateOn[n] = -1;
		}
	}

	// --- ids -----------------------------------------------------------------------------------------------
	static int FrameId(int n, int t) { return FRAME0 + n + THEN_ID * t; }
	static int FarId(int n, int t) { return FAR0 + n + THEN_ID * t; }
	Line L(int id) { let it = level.CreateLineIdIterator(id); int i = it.Next(); if (i < 0) return null; return level.lines[i]; }
	AjarFrame Fr(int n, int t) { return h ? h.FindFrame(FrameId(n, t)) : null; }
	AjarDoor DoorNo(int n)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == HINGE && Num(d) == n) return d;
		return null;
	}
	Sector DoorSector(int n, int t) { Line f = L(FrameId(n, t)); return f ? f.backsector : null; }
	int Note(Line l) { int i = noteLine.Find(l.Index()); return i < noteLine.Size() ? i : -1; }
	static double Opening(Sector s) { return s ? s.ceilingplane.ZAtPoint(s.centerspot) - s.floorplane.ZAtPoint(s.centerspot) : 0; }
	static double OpenTop(Sector s)
	{
		double top = 1e9;
		for (int i = 0; i < s.lines.Size(); i++)
		{
			Line l = s.lines[i];
			Sector o = l.frontsector == s ? l.backsector : l.frontsector;
			if (o && o != s) top = min(top, o.ceilingplane.ZAtPoint(o.centerspot));
		}
		return top - 4;
	}

	// --- each tic ---------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!ready)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			when = AjarThen.Find();
			if (!h || !when) return;
			ready = true;
		}
		let th = AjarThenHandler.Get();
		if (th && th.ready && !musicSet) { th.SetThenMusic(AFTER_MUSIC); musicSet = 1; }
		let pm = players[consoleplayer].mo;
		handEve = pm && when.TimeOf(pm.pos.xy) == EVE;
		if (!flipReady)
		{
			// the Flip's second side on the eve: a wall, the Flip seen shut in TEAL (MAP27: PINK) (its first side's faces
			// are linked blank by AjarHandler.WorldLoaded, as any door's own far side; AFTER both: FlipFaces). Only a
			// level with the Flip (the lab, MAP27): hasFlip
			flipReady = true;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor fd;
			int ws = 2;
			while (fd = AjarDoor(di.Next())) if (IsFlip(fd)) { hasFlip = true; if (fd.frame && !fd.IsOld()) ws = 3 - FlipSide(fd); }      // (MAP27's loop: hung from the first tic, its other side the wall)
			if (hasFlip && L(FlipFar(ws, EVE))) h.Link(FlipFar(ws, EVE), 0, FlipTex("AJFS", ws));
		}
		Sync();
		UseTick();
		FoundTick();
		Narrow();
		GateTick();          // (the gate lab)
	}

	// The ten-year door's frame lets no door wider than itself through: its lines (both times) block the player
	// while a wide door is in hand; walked into, it says so (once in three seconds at each). MAP27's gate (64 wide,
	// GATE_LINE) the same, walked into from either side (2026-12-16: 128 in 64). MAP27's found door the same (2026-12-22):
	// its frame's two lines and its far side's two, while it hangs there.
	const NARROWS = 7;
	Line NarrowLine(int k)
	{
		if (k < 3) return L(k == 2 ? GATE_LINE : k ? TEN_E : TEN_A);
		if (!Vacant()) return null;
		if (k < 5) return L(k == 3 ? FOUND_A : FOUND_E);
		return L(200 + FOUND_COLOUR + THEN_ID * (k - 4));
	}
	void Narrow()
	{
		let mo = players[consoleplayer].mo;
		bool wide = h.carried && DoorWide(h.carried) > 64 + 1;
		for (int k = 0; k < NARROWS; k++)
		{
			Line l = NarrowLine(k);
			if (!l) continue;
			if (!wide || (k >= 3 && !l.getPortalDestination())) { l.flags &= ~Line.ML_BLOCK_PLAYERS; continue; }
			l.flags |= Line.ML_BLOCK_PLAYERS;
			if (!mo || (narrowSaidAt[k] && level.maptime - narrowSaidAt[k] < 105)) continue;
			// walked into: in front of it within the walker's reach, between its ends, facing it (BlockingLine is not
			// kept for this line: measured, 2026-12-05)
			Vector2 d = l.delta.Unit(), n = (d.y, -d.x), r = mo.pos.xy - l.v1.p;
			if (k == 2 && (r dot n) < 0) n = -n;          // (the gate: from either side)
			double off = r dot n, along = r dot d;
			if (off < 0 || off > mo.radius + 6 || along < 0 || along > l.delta.Length()) continue;
			if (abs(Actor.DeltaAngle(mo.angle, VectorAngle(-n.x, -n.y))) > 60) continue;
			narrowSaidAt[k] = level.maptime ? level.maptime : 1;
			narrowSays++;
			h.Say(String.Format("The %s door is too wide for this %s.\nIt does not go through with you.", h.carried.Label(), k == 2 ? "gate" : "frame"));
		}
	}

	// The state of door n's doorway AFTER, and whose door hangs there (its number; 0: one of Ajar's or none).
	int StateAfter(int n, out int owner)
	{
		owner = 0;
		let f = Fr(n, AFTER);
		if (!f || !f.door) return S_SEALED;
		AjarDoor d = f.door;
		owner = Num(d);
		if (d.IsOld()) return !owner ? S_OLD_AJAR : owner == n ? S_DOOM_OWN : S_MOVED;
		return owner == n ? S_FOUND : S_LIVE;
	}

	// Where door m's self AFTER hangs: the frame (null: nowhere AFTER)
	AjarFrame AfterOf(int m)
	{
		let it = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(it.Next()))
			if (f.door && Num(f.door) == m && when.TimeOf(f.pos.xy) == AFTER) return f;
		return null;
	}

	void Sync()
	{
		// the eve: a hinge door in its own doorway is the plain doorway
		for (int n = 1; n <= DOORS; n++)
		{
			let f = Fr(n, EVE);
			if (f && f.door && !f.door.IsOld() && Num(f.door) == n) { Plain(L(FrameId(n, EVE)), true); Plain(L(FarId(n, EVE)), false); }
		}
		// AFTER: each doorway by what hangs in it
		for (int n = 1; n <= DOORS; n++)
		{
			int owner;
			int st = StateAfter(n, owner);
			if (st != afterState[n] || owner != afterOwner[n])
			{
				if (CVar.GetCVar("ajar_autotest").GetInt())
					Console.Printf("AJARTEST info hinge doorway %d AFTER: %s%s at t=%d", n, stateNames[st], owner ? String.Format(" (door %d)", owner) : "", level.maptime);
				// out of a held state into Doom's: the door shuts as Doom's
				if ((st == S_DOOM_OWN || st == S_MOVED) && afterState[n] != S_NONE && afterState[n] != S_DOOM_OWN && afterState[n] != S_MOVED)
					level.ExecuteSpecial(10 /* Door_Close */, null, null, false, AFTER_TAG + n, 64);
				afterState[n] = st;
				afterOwner[n] = owner;
				gateOn[n] = -1;
			}
		}
		if (standWas.Size() < DOORS + 1) standWas.Resize(DOORS + 1);
		for (int n = 1; n <= DOORS; n++)
		{
			// the switch "stands open" off again (or the door gone): the door shuts as Doom's
			int so = StandsOpenAt(n);
			if (standWas[n] && !so && (afterState[n] == S_DOOM_OWN || afterState[n] == S_MOVED))
				level.ExecuteSpecial(10 /* Door_Close */, null, null, false, AFTER_TAG + n, 64);
			standWas[n] = so;
		}
		for (int n = 1; n <= DOORS; n++) AfterFrameFace(n);
		for (int k = 0; k < slaveLive.Size(); k++) slaveLive[k] = false;
		for (int m = 1; m <= DOORS; m++) AfterFarFace(m);
		if (hasGate && Vacant()) for (int m = LEAF0; m < LEAF0 + 3; m++) AfterFarFace(m);      // (MAP27: a leaf hung in a hinge doorway)
		FlipFaces();
		Unslave();
		for (int n = 1; n <= DOORS; n++) AfterSector(n);
		if (Vacant()) FarDoorway();
	}

	// MAP27: The Chasm's far doorway AFTER (a frame of Ajar's cut into id's wall, line 267 of MAP24) boarded up while
	// nothing hangs in it, as the house's doorways the eve left empty (Link draws the empty frame first: this follows)
	void FarDoorway()
	{
		Line l = L(DK_A);
		let f = h.FindFrame(DK_A);
		if (!l || !f || f.door || l.getPortalDestination()) return;
		if (!(TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== SEAL)) { l.sidedef[0].SetTexture(Side.mid, TexMan.CheckForTexture(SEAL, TexMan.Type_Any)); syncs++; }
	}

	// door n's doorway AFTER: its frame face
	void AfterFrameFace(int n)
	{
		Line f = L(FrameId(n, AFTER));
		if (!f) return;
		int st = afterState[n], m = afterOwner[n];
		bool so = StandsOpenAt(n);
		if (st != S_MOVED) FitTop(f, false);
		if (st == S_DOOM_OWN && so) { SetFace(f, 0, 0, 0, 0, 0, -1, false, "", TopAfter(n)); SetTarget(f, 0); }     // (the switch)
		else if (st == S_DOOM_OWN) { DoomFace(f, TopAfter(n, true)); SetTarget(f, 0); }
		else if (st == S_MOVED)
		{
			let fr = Fr(n, AFTER);
			AjarDoor od = fr ? fr.door : null;          // (the old self in it)
			string top = m == FLIP ? FlipTex("AJFQ", FlipSide(od)) : FaceAfter(m);      // (the Flip's: its old self's side, 128 by 128)
			if (so) SetFace(f, 0, 0, 0, 0, 0, -1, false, "", top);      // (the switch: no Doom special, the portal always on)
			else DoomFace(f, top);
			FitTop(f, true);
			// the portal on while the door is open at all: under the rising door the moved door's room from its first
			// unit (the door sector behind the face stops bodies until it is open enough, as any Doom door's)
			bool open = so || Opening(DoorSector(n, AFTER)) > 0.01;
			int far = m == FLIP ? (od ? od.args[0] : 0) : FarId(m, AFTER);
			SetTarget(f, open ? far : 0);
		}
		else if (st == S_FOUND)
		{
			SetFace(f, 130, FrameId(n, AFTER), 0, 0, 0, SPAC_Use, false, "", TopAfter(n));
			SetTarget(f, 0);
		}
		else if (st == S_SEALED)
		{
			SetFace(f, 0, 0, 0, 0, 0, 0, true, SEAL, TopAfter(n));
			SetTarget(f, 0);
		}
		else        // OLD_AJAR, LIVE: standing open onto the door's far side (Link's)
		{
			let fr = Fr(n, AFTER);
			SetFace(f, 0, 0, 0, 0, 0, 0, false, "", TopAfter(n));
			SetTarget(f, fr && fr.door ? fr.door.args[0] : 0);
		}
	}

	// door m's own far face AFTER, by where its self AFTER hangs
	void AfterFarFace(int m)
	{
		if (hasFlip && (m == FlipA() || m == FlipB())) return;      // (MAP27: doorways 1 and 2's far faces are the Flip's: FlipFaces)
		Line x = L(FarId(m, AFTER));
		if (!x) return;
		AjarFrame at = AfterOf(m);
		int j = at ? Doorway(at.args[0]) : 0;
		string fc = FaceAfter(m);
		if (j == m) { if (afterState[m] == S_FOUND || StandsOpen(m)) SetFace(x, 0, 0, 0, 0, 0, 0, false, "", fc); else DoomFace(x, fc); SetTarget(x, 0); }
		else if (j && StandsOpen(m))
		{
			SetFace(x, 0, 0, 0, 0, 0, 0, false, "", fc);            // (the switch: standing open from its own room)
			SetTarget(x, FrameId(j, AFTER));
		}
		else if (j)
		{
			// leads through doorway j: its Doom door, by tag, opens from here too (its lock with it)
			int i = Note(L(FrameId(j, AFTER)));
			int sp = i >= 0 ? noteSp[i] : 12;
			int lock = sp == 13 && i >= 0 ? noteA3[i] : 0;
			if (Free(x.backsector)) { Slave(x, j, lock, fc); return; }
			bool open = Opening(DoorSector(j, AFTER)) >= OPEN;
			SetFace(x, lock ? 13 : 12, AFTER_TAG + j, 16, 150, lock, SPAC_Use | SPAC_MPush, !open, open ? "" : fc, fc);
			SetTarget(x, open ? FrameId(j, AFTER) : 0);
		}
		else if (at)
		{
			SetFace(x, 0, 0, 0, 0, 0, 0, false, "", fc);        // in a frame of Ajar's: standing open (Link's)
			SetTarget(x, at.args[0]);
		}
		else
		{
			SetFace(x, 0, 0, 0, 0, 0, 0, true, SEAL, fc);       // nowhere AFTER: boarded up
			SetTarget(x, 0);
		}
	}

	// The Flip's two far faces AFTER: the side its old self opens onto as a hinge door's far face (through a hinge
	// doorway: that doorway's Doom door, by tag, opens from here too, its lock with it; in a frame of Ajar's: standing
	// open, Link's); the other side, and both while it hangs nowhere AFTER, a wall: the Flip shut, ten years on (AJFOn)
	void FlipFaces()
	{
		if (!hasFlip) return;
		AjarFrame at = AfterOf(FLIP);
		int onto = at && at.door ? FlipSide(at.door) : 0;
		for (int k = 1; k <= 2; k++)
		{
			Line x = L(FlipFar(k, AFTER));
			if (!x) continue;
			string face = FlipTex("AJFO", k);
			// (MAP27: its sides are doorways' far faces, their door sectors shut AFTER but while a way: the upper seen is the
			// Flip shut, ten years on, 128 by 128, as a Doom door's face. The lab's sides are recesses: their upper stays)
			string top = Vacant() ? FlipTex("AJFQ", k) : "";
			int j = at ? Doorway(at.args[0]) : 0;
			if (k != onto)
			{
				SetFace(x, 0, 0, 0, 0, 0, 0, true, face, top);
				SetTarget(x, 0);
			}
			else if (j && StandsOpen(FLIP))
			{
				SetFace(x, 0, 0, 0, 0, 0, 0, false, "", top);
				SetTarget(x, FrameId(j, AFTER));
			}
			else if (j)
			{
				int i = Note(L(FrameId(j, AFTER)));
				int sp = i >= 0 ? noteSp[i] : 12;
				int lock = sp == 13 && i >= 0 ? noteA3[i] : 0;
				if (Free(x.backsector)) { Slave(x, j, lock, FlipTex("AJFQ", k)); continue; }
				bool open = Opening(DoorSector(j, AFTER)) >= OPEN;
				SetFace(x, lock ? 13 : 12, AFTER_TAG + j, 16, 150, lock, SPAC_Use | SPAC_MPush, !open, open ? "" : face, top);
				SetTarget(x, open ? FrameId(j, AFTER) : 0);
			}
			else
			{
				SetFace(x, 0, 0, 0, 0, 0, 0, false, "", top);
				SetTarget(x, at.args[0]);
			}
		}
	}

	// door n's door sector AFTER: Doom's (DOOM_OWN, MOVED) or held open; and, while a moved door's doorway is open,
	// the door sector behind that door's far face open with it where that is not free (where it is, it is a slave:
	// Slave)
	void AfterSector(int n)
	{
		Sector s = DoorSector(n, AFTER);
		if (!s || SlaveNow(s)) return;            // (a slave: Slave moves it)
		int st = afterState[n];
		bool hold = (st != S_DOOM_OWN && st != S_MOVED) || StandsOpenAt(n);
		// door n's far face leads through another doorway j that is open: its own door sector stands open with it
		AjarFrame at = AfterOf(n);
		int j = at ? Doorway(at.args[0]) : 0;
		if (j && j != n && Opening(DoorSector(j, AFTER)) >= OPEN) hold = true;
		if (at && !j) hold = true;                                 // (in a frame of Ajar's: standing open)
		// MAP27: doorway n's far face is a side of the Flip (FlipA, FlipB), and the Flip's old self opens onto it: held
		// open with it as above (in a frame of Ajar's; through another doorway that is open)
		if (hasFlip && (n == FlipA() || n == FlipB()))
		{
			AjarFrame fa = AfterOf(FLIP);
			int fj = fa ? Doorway(fa.args[0]) : 0;
			if (fa && fa.door && FlipSide(fa.door) == (n == FlipB() ? 2 : 1) && (!fj || (fj != n && Opening(DoorSector(fj, AFTER)) >= OPEN))) hold = true;
		}
		if (!hold) return;
		double top = OpenTop(s);
		if (s.ceilingplane.ZAtPoint(s.centerspot) < top - 0.01)
		{
			if (s.ceilingdata) s.ceilingdata.Destroy();
			s.MoveCeiling(64, top, -1, 1, false);
		}
	}

	// --- the moved door's far side as that side's Doom door (MOVED: the slaves) --------------------------------------
	// a sector behind a far face is free unless it is the live Doom door of a hinge doorway (DOOM_OWN, MOVED)
	bool Free(Sector b)
	{
		if (!b) return false;
		for (int n = 1; n <= DOORS; n++)
			if ((afterState[n] == S_DOOM_OWN || afterState[n] == S_MOVED) && DoorSector(n, AFTER) == b) return false;
		return true;
	}
	int SlaveSlot(Line x)
	{
		int i = slaveLine.Find(x.Index());
		if (i < slaveLine.Size()) return i;
		slaveLine.Push(x.Index()); slaveOf.Push(0); slaveLive.Push(false); slaveBase.Push(x.backsector.ceilingplane.ZAtPoint(x.backsector.centerspot));
		slaveMZ.Push(0); slaveMD.Push(0);
		return slaveLine.Size() - 1;
	}
	bool SlaveNow(Sector s)
	{
		for (int k = 0; k < slaveLine.Size(); k++) if (slaveOf[k] && level.lines[slaveLine[k]].backsector == s) return true;
		return false;
	}
	// far face x leads through doorway j (its lock with it); the free sector behind it is that side's door: its ceiling
	// as open above its floor as doorway j's door sector each tic (at most its own open top), put there at once (at the
	// level's start, at a change); a body under it sends the master up again (destroyed, Door_Raise on its tag, as a
	// Doom door that meets one), so that the two never part. The door's face on the upper (it rides on the ceiling),
	// nothing across the face (the shut sector stops bodies), the portal on while it is open at all; as the master starts
	// up or down, the Doom door's sound here too (sndseq.txt DoorOpenNormal, DoorCloseNormal: Door_Raise's at speed 16)
	void Slave(Line x, int j, int lock, string face)
	{
		Sector b = x.backsector, ms = DoorSector(j, AFTER);
		if (!ms) return;
		int k = SlaveSlot(x);
		double mz = ms.ceilingplane.ZAtPoint(ms.centerspot);
		bool fresh = slaveOf[k] != j;
		if (fresh) { slaveMZ[k] = mz; slaveMD[k] = 0; }
		slaveOf[k] = j;
		slaveLive[k] = true;
		SetFace(x, lock ? 13 : 12, AFTER_TAG + j, 16, 150, lock, SPAC_Use | SPAC_MPush, false, "", face);
		FitTop(x, true);
		// the master's way: a start up or down sounds here as at the master
		int d = mz > slaveMZ[k] + 0.01 ? 1 : mz < slaveMZ[k] - 0.01 ? -1 : 0;
		if (d && d != slaveMD[k])
		{
			b.StartSoundSequence(SND_CEILING, d > 0 ? 'DoorOpenNormal' : 'DoorCloseNormal', 0);
			slaveSndTic.Push(level.maptime); slaveSndDir.Push(d); slaveSndSec.Push(b.Index());
		}
		slaveMZ[k] = mz; slaveMD[k] = d;
		// the slave's ceiling
		double fl = b.floorplane.ZAtPoint(b.centerspot), cz = b.ceilingplane.ZAtPoint(b.centerspot);
		double want = clamp(fl + Opening(ms), fl, max(fl, OpenTop(b)));
		if (abs(cz - want) > 0.01)
		{
			if (b.ceilingdata) b.ceilingdata.Destroy();
			b.MoveCeiling(abs(want - cz), want, -1, want > cz ? 1 : -1, false);
			// a body under it: the ceiling stays where it was (MoveCeiling's result does not say so when the move
			// reaches its destination in one step, as here)
			if (want < cz && b.ceilingplane.ZAtPoint(b.centerspot) > want + 0.01)
			{
				if (ms.ceilingdata) ms.ceilingdata.Destroy();
				level.ExecuteSpecial(12 /* Door_Raise */, null, null, false, AFTER_TAG + j, 16, 150);
				slaveBounces++;
			}
		}
		SetTarget(x, Opening(b) > 0.01 ? FrameId(j, AFTER) : 0);
	}
	// a far face that was a slave and is none this tic: its sector, where it is still free and nothing moves it, given
	// back its ceiling as it was (where it is a hinge doorway's live Doom door now, Doom's: Sync shuts it)
	void Unslave()
	{
		for (int k = 0; k < slaveLine.Size(); k++)
		{
			if (slaveLive[k] || !slaveOf[k]) continue;
			slaveOf[k] = 0;
			Line x = level.lines[slaveLine[k]];
			Sector b = x.backsector;
			FitTop(x, false);
			if (!Free(b) || b.ceilingdata) continue;
			double cz = b.ceilingplane.ZAtPoint(b.centerspot);
			if (cz < slaveBase[k] - 0.01) b.MoveCeiling(slaveBase[k] - cz, slaveBase[k], -1, 1, false);
		}
	}
	// USE at a MOVED doorway's face while its door is open but under OPEN. Its portal is on then (since 2026-12-08), and
	// GZDoom gives no USE to the special of a line that is a portal: the press went through and the door went on as it
	// was, where id's door (and this one, until then portal-less under OPEN) goes back up as it shuts, or down as it
	// rises (and a far face that is a slave, Slave, was a wall under OPEN that had the USE). So the press is seen here
	// and given to the face's own special, as the engine would have: the player in
	// front of the face, facing it, its line met along the aim within the use range before any other portal. At OPEN
	// and over, as before: the press goes through. (A far face's special opens by tag and so never turns a moving door,
	// as before too.) Seen in play by the use button going down in this tic's command (read before the player's think,
	// whose use trace comes after); the tests, whose USE is the player's CheckUse with the button set and cleared at
	// once, call MovedUse after it (hingetest.zs PressUse).
	bool useWas;
	int movedUses;          // (the tests)
	void UseTick()
	{
		let mo = players[consoleplayer].mo;
		if (!mo || !mo.player) return;
		bool down = (mo.player.cmd.buttons & BT_USE) != 0;
		bool press = down && !useWas;
		useWas = down;
		if (press) MovedUse(mo);
	}
	bool MovedUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!ready || !pp || mo.health <= 0) return false;
		Vector2 from = mo.pos.xy, dir = Actor.AngleToVector(mo.angle);
		double range = pp.UseRange;
		// the doorways' faces, then the far faces that are slaves (theirs opens by tag: it turns no moving door, but its
		// USE is seen, as when the face was a still wall under OPEN: "Ten years on its hinges", Doom's lock)
		int faces = max(afterState.Size() - 1, 0);
		for (int i = 1; i <= faces + slaveLine.Size(); i++)
		{
			Line l;
			double o;
			if (i <= faces)
			{
				if (afterState[i] != S_MOVED) continue;
				l = L(FrameId(i, AFTER));
				o = Opening(DoorSector(i, AFTER));
			}
			else
			{
				int k = i - faces - 1;
				if (!slaveOf[k]) continue;
				l = level.lines[slaveLine[k]];
				o = Opening(l.backsector);
			}
			if (!l || !l.getPortalDestination() || level.PointOnLineSide(from, l) != 0) continue;
			if (o <= 0.01 || o >= OPEN) continue;
			double t = AjarLeafRoom.RayHit(from, dir, l.v1.p, l.v2.p);
			if (t < 0 || t > range) continue;
			Array<int> skip;
			skip.Push(l.Index());
			if (h.FirstPortal(mo, from, dir, range, skip) < t) continue;
			movedUses++;
			l.Activate(mo, 0, SPAC_Use);
			return true;
		}
		return false;
	}

	// a face's upper where it is a moved door's: scaled to show the whole picture where that is taller than the opening it
	// stands in (MAP27: AJHB5, 128, in the yard's 112); else (on: false) at its own scale
	void FitTop(Line l, bool on)
	{
		double want = 1;
		if (on && l.frontsector)
		{
			Sector f = l.frontsector;
			double room = f.ceilingplane.ZAtPoint(f.centerspot) - f.floorplane.ZAtPoint(f.centerspot);
			Vector2 sz = TexMan.GetScaledSize(l.sidedef[0].GetTexture(Side.top));
			if (room > 1 && sz.y > room + 0.5) want = sz.y / room;
		}
		if (abs(l.sidedef[0].GetTextureYScale(Side.top) - want) > 0.0001) { l.sidedef[0].SetTextureYScale(Side.top, want); syncs++; }
	}

	// --- line plumbing ---------------------------------------------------------------------------------------
	void SetTarget(Line l, int to)
	{
		if (!l) return;
		Line d = l.getPortalDestination();
		Line want = to ? L(to) : null;
		if (d == want) return;
		level.ExecuteSpecial(107 /* Line_SetPortalTarget */, null, null, false, l.GetID(0), to);
		syncs++;
	}

	// a face that is Doom's again: its own special back, not blocking, nothing drawn across it, its door on top
	void DoomFace(Line l, string top)
	{
		int i = Note(l);
		int sp = i >= 0 ? noteSp[i] : 0;
		SetFace(l, sp, 0, i >= 0 ? noteA1[i] : 0, i >= 0 ? noteA2[i] : 0, i >= 0 ? noteA3[i] : 0, i >= 0 ? noteAct[i] : -1, false, "", top);
	}

	void SetFace(Line l, int sp, int a0, int a1, int a2, int a3, int act, bool solid, string mid, string top)
	{
		bool changed = false;
		if (l.special != sp || l.args[0] != a0 || l.args[1] != a1 || l.args[2] != a2 || l.args[3] != a3)
		{
			l.special = sp; l.args[0] = a0; l.args[1] = a1; l.args[2] = a2; l.args[3] = a3; l.args[4] = 0;
			changed = true;
		}
		if (act >= 0 && l.activation != act)
		{
			l.activation = act;
			changed = true;
		}
		if (sp && !(l.flags & Line.ML_REPEAT_SPECIAL)) { l.flags |= Line.ML_REPEAT_SPECIAL; changed = true; }
		int solidFlags = Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK;
		if (solid != ((l.flags & solidFlags) == solidFlags)) { if (solid) l.flags |= solidFlags; else l.flags &= ~solidFlags; changed = true; }
		TextureID cur = l.sidedef[0].GetTexture(Side.mid);
		if (mid == "" ? !cur.IsNull() : (cur.IsNull() || !(TexMan.GetName(cur) ~== mid)))
		{
			TextureID m;
			if (mid == "") m.SetNull(); else m = TexMan.CheckForTexture(mid, TexMan.Type_Any);
			l.sidedef[0].SetTexture(Side.mid, m);
			changed = true;
		}
		if (top != "" && !(TexMan.GetName(l.sidedef[0].GetTexture(Side.top)) ~== top))
		{
			l.sidedef[0].SetTexture(Side.top, TexMan.CheckForTexture(top, TexMan.Type_Any));
			changed = true;
		}
		if (changed) syncs++;
	}

	// the eve: a face of a door hung in its own doorway, no portal, nothing across it
	void Plain(Line l, bool frame)
	{
		if (!l) return;
		SetTarget(l, 0);
		int solidFlags = Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK;
		if (l.flags & solidFlags) { l.flags &= ~solidFlags; syncs++; }
		if (!l.sidedef[0].GetTexture(Side.mid).IsNull()) { TextureID t; t.SetNull(); l.sidedef[0].SetTexture(Side.mid, t); syncs++; }
	}

	// --- USE AFTER with a door in hand at a door of the house: nothing AFTER comes off its hinges ------------
	override void WorldLinePreActivated(WorldEvent e)
	{
		if (MouthUsed(e)) return;
		if (!ready || e.ActivationType != SPAC_Use || !e.Thing || !e.Thing.player || !h.carried) return;
		Line l = e.ActivatedLine;
		int id = l.GetID(0);
		int n = Doorway(id);
		bool far = false;
		for (int k = 1; k <= DOORS; k++) if (id == FarId(k, AFTER)) far = true;
		if (hasFlip && (id == FlipFar(1, AFTER) || id == FlipFar(2, AFTER))) far = true;      // (the Flip's, the flip lab)
		if (hasGate && Vacant() && LeafK(id - FAR0 - THEN_ID * AFTER)) far = true;            // (MAP27: the leaves')
		if (!(n && id == FrameId(n, AFTER)) && !far) return;
		if (afterSaidAt && level.maptime - afterSaidAt < QUIET) return;
		afterSaidAt = level.maptime ? level.maptime : 1;
		afterSays++;
		h.Say("Ten years on its hinges.\nIt will not come off.");
	}

	// MAP27: the hole's face toward the hall at either time, while the wall is whole, the mouth bricked up (its special is there
	// for USE to be seen: never run). Said from the hall only (its front), and not again within MOUTH_QUIET tics
	bool MouthUsed(WorldEvent e)
	{
		Line l = e.ActivatedLine;
		if (!Vacant() || !l || (l.GetID(0) != MOUTH_ID && l.GetID(0) != EVE_MOUTH_ID)) return false;
		bool eve = l.GetID(0) == EVE_MOUTH_ID;
		e.ShouldActivate = false;
		if (!ready || e.ActivationType != SPAC_Use || !e.Thing || !e.Thing.player || holeBurst) return true;
		if (level.PointOnLineSide(e.Thing.pos.xy, l) != 0) return true;
		mouthUses++;
		int was = eve ? mouthEveSaidAt : mouthSaidAt;
		if (was && level.maptime - was < MOUTH_QUIET) return true;
		if (eve) { mouthEveSaidAt = level.maptime ? level.maptime : 1; mouthEveSays++; }
		else { mouthSaidAt = level.maptime ? level.maptime : 1; mouthSays++; }
		SayLong(eve ? MOUTH_EVE_SAYS : MOUTH_SAYS);
		e.Thing.A_StartSound("*usefail", CHAN_VOICE);
		return true;
	}

	// --- the found door's lines ----------------------------------------------------------------------------
	void FoundTick()
	{
		AjarDoor d = null;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor e;
		while (e = AjarDoor(it.Next())) if (IsFound(e)) d = e;
		if (!d) return;
		if (!foundKnown) { foundKnown = true; foundAsFound = d.frame && d.frame.args[0] == FOUND_A; }
		bool holds = h.carried == d;
		if (holds && !foundHad && foundAsFound && !foundTook)
		{
			foundTook = true;
			foundTakenSays++;
			h.Say("This door was found hanging.\nNobody has hung it yet.");
		}
		if (holds) foundAsFound = false;
		if (!holds && foundHad && d.frame && d.frame.args[0] == FOUND_E && !foundHungSays)
		{
			foundHungSays++;
			h.Say("Ten years on it still hangs there: the door you found.");
		}
		foundHad = holds;
	}
	// =============================================================================================================
	// The gate lab (PLAN.md, "The gate lab (built 2026-12-07)"; tools/map_hinge.py gate()): MAP27's second version's
	// gate of three Doom leaves, on this lab. The leaves are hinge doors LEAF0 (left), LEAF0 + 1 (middle), LEAF0 + 2
	// (right), each with its own far side in the gatehouse's south wall (FAR0 + n: 328.. AFTER, 348.. on the eve), side by
	// side in that order; the hall's north wall holds the row, three frames of 128 flush (ROW0 .. ROW0 + 2: 127.. AFTER,
	// 147.. on the eve), so that in order the three are one opening 384 wide onto the gatehouse. What is the gate's own:
	//   * the leaves' look and names (ShowLeaf, Name, Back, Hand, Face): id's BIGDOOR5 with Ajar's iron over the three;
	//     a door hung in a frame of the row is not drawn (RowLeaf): its box stays at the frame's mouth for USE;
	//   * the posts (GatePosts, AjarGatePost): at each seam of the row whose two frames both hold a door and not two
	//     leaves in order (k, k + 1), a solid post stands in the recess against the seam, in the hall; and at each seam
	//     of the far sides whose two leaves both open and do not hang side by side in order in the row, in the
	//     gatehouse; at both times, by what hangs at that time (AFTER: the old selves). So no body astride such a seam
	//     is ever taken across by the westmost line it touches (the jigsaw lab's trap in a jamb);
	//   * nothing in or out while a body is in the opening (GateBusy): a door is not taken from, hung in or swapped in a
	//     frame of the row, nor is a leaf taken from any frame, while a body (a monster, the player) has its box within
	//     24 of the frame's line or of the far side its door opens onto (the user himself: across the line). The switch
	//     gateNoRefuse (the tests) lets it go, to see what the hinge rules alone do;
	//   * the row closed to monsters going out (RowBlock): on the eve each frame line of the row blocks monsters
	//     (ML_BLOCKMONSTERS) unless a monster's box is across it (one coming in);
	//   * rule T (TenantTick): nothing waits in the gatehouse. On the eve, when the row holds the three leaves in order
	//     and no tenant lives, a spider mastermind (AjarGateTenant: Doom II's own) appears at the gatehouse's far end and
	//     walks through the gate into the hall: Doom's chase at a lure (an AjarLure) set in front of the gate's middle,
	//     then past its line, then deep into the hall; it neither shoots nor bites while it comes; held while the gate
	//     is not whole or a body stands where it would come out. Wholly in (its box clear of the row by 40), it is
	//     Doom's monster after the player. Another comes only when the gate has been broken (not whole) and made whole
	//     again, and none lives;
	//   * AFTER follows the eve at once (HoleTick): while a tenant lives in the hall on the eve, the hall's east wall
	//     AFTER is burst (the hole sector HOLE_TAG open 112 high, broken edges, rubble, the tenant's bones in the pocket);
	//     else whole (shut: never on anybody: a body in the hole keeps it open until it is out). then.zs's company does
	//     not take the tenant (GateNoCompany): the eve's tenant is not AFTER.
	//   * MAP27's clues to the secret way (PLAN.md, "MAP27: the secret way's clues and its count", 2026-12-08): AFTER while
	//     whole the hall's face of the hole is its mouth bricked up (HoleFaces27; USE there says so: MouthUsed); a tenant
	//     (one comes again after a death: "Again.", SpawnTenant: since the gate as a loop there is one, ever); The pocket AFTER is a counted secret (the map's: tools/map_vacant.py pocket()). These lines stay
	//     on the screen at least five seconds (SayLong). Since 2026-12-22 the eve's mouth shows the same patch, its mortar
	//     fresh (EVE_MOUTH_ID), and the tenant brings it down before his eyes (WallTick).
	const LEAF0 = 8;               // the leaves: hinge doors 8, 9, 10 (left, middle, right)
	const ROW0 = 107;              // the row's frames 107..109 (+ 20 AFTER, + 40 the eve)
	const SPARE = 116;             // the hall's other frame (136 AFTER, 156 the eve)
	const HOLE_TAG = 952;          // AFTER: the burst wall's hole sector
	const SHIFT_X = 5120;          // a time's x offset (map_hinge.SHIFT): AFTER 1, the eve 2
	const HOLE_HIGH = 112;
	const BUSY = 24;               // how near a line a body is "in the opening"
	const COMING = "The gate is whole.\nSomething big is coming through.";      // (MAP27: as the tenant starts to come)
	// MAP27, the secret way's clues (PLAN.md, "MAP27: the secret way's clues and its count", 2026-12-08; the words a first
	// wording, Vadim's to change): a tenant comes again after one has died in this level (tenantDeaths, kept in a save);
	// USE AFTER at the
	// hole's face toward the hall while the wall is whole (MOUTH_ID: map_vacant.MOUTH_ID; its upper the mouth bricked up,
	// BRICK27, tools/gfx_hinge.py; burst, id's wall WALL27 and no special: HoleFaces27), from the hall, not more often
	// than every MOUTH_QUIET tics
	const COMING_AGAIN = "The gate is whole.\nSomething big is coming through. Again.";
	const MOUTH_SAYS = "Bricked up years ago.\nNothing you carry will bring it down.";
	const MOUTH_EVE_SAYS = "Bricked up not long ago.\nNothing you carry will bring it down.";      // (the eve: the same patch, its mortar fresh)
	// MAP27's lines above (COMING, COMING_AGAIN, MOUTH_SAYS, MOUTH_EVE_SAYS) stay on the screen at least SAY_LONG
	// tics: AjarHandler.Say shows a line by Console.MidPrint for con_midtime seconds (3 by default), so it is printed again
	// as it is just before it would go, while it is still the last line said (h.said: a later line of any kind ends it).
	// Each print also goes to the console's log.
	const SAY_LONG = 175;
	string longSaid;
	int longUntil, longNext, longPrints;     // (the tests read longPrints)
	const MOUTH_ID = 952;
	const EVE_MOUTH_ID = 957;      // (tools/map_vacant.py EVE_MOUTH_ID)
	const MOUTH_QUIET = 105;
	const BRICK27 = "AJGBRK27";
	const BRICK27S = "AJGBRK2S";    // (AFTER while the house is still: map27.zs Still)
	const WALL27 = "BIGBRIK3";
	const EVE_WALL27 = "AJIEX3";   // (the hall's wall on the eve, over its hole)
	int tenantDeaths, againSays, mouthSays, mouthEveSays, mouthSaidAt, mouthEveSaidAt;     // (the tests read the counts)
	int diedAt, mouthUses;      // (the tests: the last tenant's death, USEs at the mouth)
	Actor mouthLight;              // MAP27 AFTER: the small neutral light before the bricked-up mouth, exactly while whole
	enum EGate { G_NONE, G_COMING, G_ENTERING, G_FREE, G_WALL };
	bool hasGate, gateReady, gateSpent, gateNoRefuse, holeBurst;
	Actor tenant, gateLure;
	Array<double> holeOff;      // (MAP27: the burst wall's face's own offsets, both sides)
	int gatePhase, tenantsMade, tenantMaxAlive, tenantAt, tenantFirstIn, tenantClear, gateRefusals, holeChanges, holeStuck;
	int comingSays;                // (MAP27, the tests) the line as the tenant starts to come
	double tenantSpeed;
	Array<AjarGatePost> posts;     // by time (0 AFTER, 1 the eve) x (0, 1 the hall's seams; 2, 3 the gatehouse's)
	Array<Actor> holeDress;
	int postsOn;                   // (the tests) the posts standing, a bit each (as `posts`)

	clearscope static int LeafK(int n) { return n >= LEAF0 && n <= LEAF0 + 2 ? n - LEAF0 + 1 : 0; }
	// the frame line id's place in the row (1..3) at either time, 0 if not the row's
	// MAP27's row on the eve, a frame empty: the eve's empty frames' family (an empty panel between jambs under a lintel,
	// tools/gfx_hinge.py row_frame_textures), not AJFRAME flush in the wall
	clearscope static string RowBlank(int id, string tex)
	{
		if (Vacant() && tex ~== "AJFRAME" && EveRow(id)) return "AJROWF";
		return tex;
	}
	clearscope static int RowOf(int id) { for (int t = 1; t <= 2; t++) { int k = id - ROW0 - THEN_ID * t; if (k >= 0 && k <= 2) return k + 1; } return 0; }
	clearscope static bool EveRow(int id) { return id >= ROW0 + 2 * THEN_ID && id <= ROW0 + 2 + 2 * THEN_ID; }      // (the row's, on the eve)
	clearscope static bool GateNoCompany(Actor a) { return a is "AjarGateTenant"; }
	Line RowLine(int k, int t) { return L(ROW0 + k - 1 + THEN_ID * t); }
	Line FarLine(int k, int t) { return L(FAR0 + LEAF0 + k - 1 + THEN_ID * t); }
	static Vector2 Front(Line l) { return (l.delta.y, -l.delta.x).Unit(); }
	static Vector2 Mid(Line l) { return (l.v1.p + l.v2.p) / 2; }
	// the leaf (1..3) hung in row frame k at time t, 0 if none (or another door); `hung`: any door at all
	int RowLeafAt(int k, int t, out bool hung)
	{
		let f = h.FindFrame(ROW0 + k - 1 + THEN_ID * t);
		hung = f && f.door;
		return hung ? LeafK(Num(f.door)) : 0;
	}
	bool Whole(int t)
	{
		bool hung;
		for (int k = 1; k <= 3; k++) if (RowLeafAt(k, t, hung) != k) return false;
		return true;
	}
	// where the time t's hall, gatehouse are (map_hinge.HALL, GATEHOUSE; the hall to its row's lines, the gatehouse to its
	// far sides' lines). MAP27 (tools/map_vacant.py, MAP10's frame): the south-east hall with its aisle (x 384..2000, y
	// -864..736; the row's lines at x 2000) and on the eve the pocket behind the burst wall (x 1984..2304, y -656..-272);
	// the gatehouse x 1128..1656, y 3648..4352
	static bool InHall(Vector2 p, int t)
	{
		double x = p.x - SHIFT_X * t;
		if (Vacant()) return (x >= 384 && x <= 2000 && p.y >= -864 && p.y <= 736) || (x >= 1984 && x <= 2304 && p.y >= -656 && p.y <= -272);
		return x >= -320 && x <= 448 && p.y >= -3600 && p.y <= -3072;
	}
	static bool InGatehouse(Vector2 p, int t)
	{
		double x = p.x - SHIFT_X * t;
		if (Vacant()) return x >= 1128 && x <= 1656 && p.y >= 3648 && p.y <= 4352;
		return x >= -1664 && x <= -1152 && p.y >= -3216 && p.y <= -2688;
	}

	static void ShowLeaf(AjarDoor d)
	{
		static const name spr[] = { 'AJGA', 'AJGA', 'AJGB', 'AJGC' };
		static const name old[] = { 'AJGD', 'AJGD', 'AJGI', 'AJGW' };      // (MAP27 AFTER: the old age, OldLeaf)
		d.A_RemoveLight('glow');
		d.glowR = 0;
		if (d.IsOld() && d.frame && Doorway(d.frame.args[0])) { d.bInvisible = true; if (!d.bNoBlockmap) d.A_ChangeLinkFlags(1); return; }
		if (d.bNoBlockmap) d.A_ChangeLinkFlags(0);
		d.sprite = Actor.GetSpriteIndex(OldLeaf(d) ? old[LeafK(Num(d))] : spr[LeafK(Num(d))]);
		if (OldLeaf(d) && d.frame) LeafLight(d);
		if (!d.frame) d.Scale = (128.0 / 64, 128.0 / 96);
		d.bInvisible = false;
	}
	// an old leaf AFTER has a light on it wherever it hangs (in a dark hall it read as a dark panel, not a rusted door;
	// attached again now and then, GateTick: a saved game keeps the door)
	static void LeafLight(AjarDoor d)
	{
		d.A_AttachLight('rust', DynamicLight.PointLight, Color(255, 255, 214, 170), 144, 144, DynamicLight.LF_ATTENUATE, (52, 0, 88));
	}
	// a door in a frame of the row (the gate lab; MAP27: any but the gate's leaves): not drawn; its box at the frame's mouth,
	// so that USE there takes it
	static void RowLeaf(AjarDoor d)
	{
		d.A_RemoveLight('glow');
		d.glowR = 0;
		let it = level.CreateLineIdIterator(d.frame.args[0]);
		int i = it.Next();
		if (i >= 0)
		{
			Line l = level.lines[i];
			Vector2 n = Front(l), p = Mid(l) + n * 20;
			d.SetOrigin((p, d.frame.pos.z), false);
			d.angle = VectorAngle(n.x, n.y);
		}
		d.bInvisible = true;
		if (d.bNoBlockmap) d.A_ChangeLinkFlags(0);
	}

	// --- nothing in or out while a body is in the opening -------------------------------------------------------
	// a body near line l: its box within `e` of the segment (the lines here run along x or y)
	static bool BoxNear(Actor a, Line l, double e)
	{
		double r = a.radius + e;
		double lx1 = min(l.v1.p.x, l.v2.p.x), lx2 = max(l.v1.p.x, l.v2.p.x), ly1 = min(l.v1.p.y, l.v2.p.y), ly2 = max(l.v1.p.y, l.v2.p.y);
		return a.pos.x + r > lx1 && a.pos.x - r < lx2 && a.pos.y + r > ly1 && a.pos.y - r < ly2;
	}
	Actor BodyAt(Line l, Actor user)
	{
		if (!l) return null;
		Vector2 c = Mid(l);
		let it = BlockThingsIterator.CreateFromPos(c.x, c.y, l.frontsector.floorplane.ZAtPoint(c), 128, l.delta.Length() / 2 + 160, false);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!a.bSolid || a.health <= 0 || !(a.bIsMonster || a.player)) continue;
			if (BoxNear(a, l, a == user ? -1 : BUSY)) return a;
		}
		return null;
	}
	bool GateBusy(AjarHandler hh, AjarFrame f, Actor user)
	{
		if (!hasGate || gateNoRefuse) return false;
		AjarDoor d = f.door, c = hh.carried;
		bool row = RowOf(f.args[0]) != 0;
		if (!row && !(d && LeafK(Num(d))) && !(c && LeafK(Num(c)))) return false;
		if (d && d.IsOld()) return false;            // (rusted: UseFrame says so)
		if (!d && !c) return false;
		Actor a = BodyAt(L(f.args[0]), user);
		if (!a && d) a = BodyAt(L(d.args[0]), user);
		if (!a && c) a = BodyAt(L(hh.FarAt(c, f)), user);
		if (!a) return false;
		gateRefusals++;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: refused at %d, %s at (%.0f,%.0f)", f.args[0], a.GetClassName(), a.pos.x, a.pos.y);
		hh.Say(d ? "Something is in the opening.\nThe door will not come off now." : "Something is in the opening.\nThe door will not go in now.");
		return true;
	}

	// --- each tic -------------------------------------------------------------------------------------------------
	void GateTick()
	{
		if (!gateReady)
		{
			gateReady = true;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (LeafK(Num(d))) hasGate = true;
			if (!hasGate) return;
			MakePosts();
		}
		if (!hasGate) return;
		LongTick();
		if (Vacant()) { FoundGateTick(); EveCompanyTick(); GateBonesTick(); }
		if (Vacant() && level.maptime % 35 == 3)
		{
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.frame && OldLeaf(d) && !d.bInvisible) LeafLight(d);
		}
		GatePosts();
		RowBlock();
		TenantTick();
		HoleTick();
	}

	// MAP27: a tenant dies, however (its death counted for COMING_AGAIN)
	override void WorldThingDied(WorldEvent e)
	{
		if (!Vacant() || !hasGate || !e.Thing || !(e.Thing is "AjarGateTenant")) return;
		tenantDeaths++;
		diedAt = level.maptime;
		bool cameIn = (e.Thing == tenant && tenantFirstIn > 0) || InHall(e.Thing.pos.xy, EVE);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: a tenant dies at t=%d (deaths %d, %s)", level.maptime, tenantDeaths, cameIn ? "it had come into the hall" : "it had not come into the hall");
	}
	// MAP27's clue lines, held SAY_LONG tics (above)
	void SayLong(string msg)
	{
		if (!h) return;
		h.Say(msg);
		longSaid = msg;
		longUntil = level.maptime + SAY_LONG;
		longNext = level.maptime + LongEvery();
	}
	static int LongEvery()
	{
		let cv = CVar.FindCVar("con_midtime");
		return max(1, int((cv ? cv.GetFloat() : 3.0) * TICRATE) - 3);
	}
	void LongTick()
	{
		if (longSaid == "") return;
		if (!h || h.said != longSaid || level.maptime >= longUntil) { longSaid = ""; return; }
		if (level.maptime < longNext) return;
		Console.MidPrint(smallfont, longSaid);
		longPrints++;
		longNext = level.maptime + LongEvery();
	}

	// the posts: made once, at both times, at the row's two seams and the far sides' two
	void MakePosts()
	{
		for (int t = AFTER; t <= EVE; t++)
		{
			for (int s = 1; s <= 4; s++)
			{
				Line a = s <= 2 ? RowLine(s, t) : FarLine(s - 2, t);
				Line b = s <= 2 ? RowLine(s + 1, t) : FarLine(s - 1, t);
				if (!a || !b) { posts.Push(null); continue; }
				Vector2 v = (a.v1.p - b.v1.p).Length() < 0.5 || (a.v1.p - b.v2.p).Length() < 0.5 ? a.v1.p : a.v2.p;
				Vector2 p = v + Front(a) * 9;
				let post = AjarGatePost(Actor.Spawn("AjarGatePost", (p, a.frontsector.floorplane.ZAtPoint(p))));
				if (post) { post.bSolid = false; post.bInvisible = true; }
				posts.Push(post);
			}
		}
	}
	void GatePosts()
	{
		int bits = 0;
		for (int t = AFTER; t <= EVE; t++)
		{
			Array<int> lk, inRow, hung;
			lk.Resize(4); inRow.Resize(4); hung.Resize(4);
			for (int k = 0; k < 4; k++) { lk[k] = 0; inRow[k] = 0; hung[k] = 0; }
			for (int k = 1; k <= 3; k++) { bool hg; lk[k] = RowLeafAt(k, t, hg); hung[k] = hg; if (lk[k]) inRow[lk[k]] = k; }
			for (int s = 1; s <= 4; s++)
			{
				bool on;
				if (s <= 2) on = hung[s] != 0 && hung[s + 1] != 0 && !(lk[s] != 0 && lk[s + 1] == lk[s] + 1);
				else
				{
					int j = s - 2;          // the far sides of leaves j and j + 1
					Line a = FarLine(j, t), b = FarLine(j + 1, t);
					bool open = a && b && a.getPortalDestination() && b.getPortalDestination();
					on = open && !(inRow[j] != 0 && inRow[j + 1] == inRow[j] + 1);
				}
				let post = posts[(t - AFTER) * 4 + s - 1];
				if (!post) continue;
				if (on) bits |= 1 << ((t - AFTER) * 4 + s - 1);
				if (post.bSolid == on) continue;
				post.bSolid = on;
				post.bInvisible = !on;
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: post %d at %s %s at t=%d", s, t == EVE ? "the eve" : "AFTER", on ? "up" : "down", level.maptime);
			}
		}
		postsOn = bits;
	}

	// the eve's row: each frame line blocks monsters but one coming in across it
	void RowBlock()
	{
		for (int k = 1; k <= 3; k++)
		{
			Line l = RowLine(k, EVE);
			if (!l) continue;
			bool across = false;
			Vector2 c = Mid(l);
			let it = BlockThingsIterator.CreateFromPos(c.x, c.y, l.frontsector.floorplane.ZAtPoint(c), 128, 256, false);
			while (it.Next()) { Actor a = it.thing; if (a.bIsMonster && a.health > 0 && BoxNear(a, l, 0)) across = true; }
			if (across) l.flags &= ~Line.ML_BLOCKMONSTERS;
			else l.flags |= Line.ML_BLOCKMONSTERS;
		}
	}

	// --- rule T ----------------------------------------------------------------------------------------------------
	void TenantTick()
	{
		bool whole = Whole(EVE);
		int alive = 0;
		let ti = ThinkerIterator.Create("AjarGateTenant");
		Actor a;
		while (a = Actor(ti.Next())) if (a.health > 0) alive++;
		tenantMaxAlive = max(tenantMaxAlive, alive);
		bool lives = tenant && tenant.health > 0;
		if (!whole && !lives && !burstKept) gateSpent = false;      // (MAP27 since the gate as a loop: one tenant, ever)
		      // a break counts only while no tenant lives (tools/puzzle27v2.py: "waiting")
		if (whole && !gateSpent && !lives && SpawnTenant()) { gateSpent = true; lives = true; }
		if (!lives)
		{
			if (gatePhase != G_NONE) { gatePhase = G_NONE; if (gateLure) gateLure.Destroy(); }
			return;
		}
		if (tenant.FindInventory("AjarSense")) tenant.TakeInventory("AjarSense", 1);      // (its door sense is the gate's)
		Steer(whole);
	}
	bool SpawnTenant()
	{
		Line m = FarLine(2, EVE);
		if (!m) return false;
		Vector2 n = Front(m), p = Mid(m) + n * 376;       // the gatehouse's far end
		double z = level.PointInSector(p).floorplane.ZAtPoint(p);
		let it = BlockThingsIterator.CreateFromPos(p.x, p.y, z, 100, 128 + 64, false);
		while (it.Next()) { Actor b = it.thing; if (b.bSolid && abs(b.pos.x - p.x) < b.radius + 128 && abs(b.pos.y - p.y) < b.radius + 128) return false; }
		tenant = Actor.Spawn("AjarGateTenant", (p, z));
		if (!tenant) return false;
		Actor.Spawn("TeleportFog", (p, z + 16));
		tenant.angle = VectorAngle(-n.x, -n.y);
		tenant.TakeInventory("AjarSense", 1);
		tenant.bNoBlockMonst = Vacant();       // (MAP27: the far sides block The Chasm's tenants; the tenant comes through them)
		tenantSpeed = tenant.speed;
		if (!gateLure) gateLure = Actor.Spawn("AjarLure", (p, z));
		tenant.target = gateLure;
		tenant.SetState(tenant.SeeState);
		gatePhase = G_COMING;
		tenantsMade++;
		tenantAt = level.maptime;
		tenantFirstIn = tenantClear = 0;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: a tenant comes (%d) at t=%d", tenantsMade, level.maptime);
		if (Vacant() && h)        // (MAP27: the player who made it whole is in the hall)
		{
			bool again = tenantDeaths > 0;
			SayLong(again ? COMING_AGAIN : COMING);
			comingSays++;
			if (again) againSays++;
		}
		return true;
	}
	void Mute(bool hold)
	{
		tenant.reactiontime = 4;
		tenant.bJustHit = false;
		if (tenant.MissileState && tenant.InStateSequence(tenant.CurState, tenant.MissileState)) tenant.SetState(tenant.SeeState);
		if (tenant.InStateSequence(tenant.CurState, tenant.SpawnState)) tenant.SetState(tenant.SeeState);
		tenant.speed = hold ? 0 : tenantSpeed;
		if (!gateLure) gateLure = Actor.Spawn("AjarLure", tenant.pos);
		tenant.target = gateLure;
	}
	void Lure(Vector2 to) { gateLure.SetOrigin((to, level.PointInSector(to).floorplane.ZAtPoint(to)), false); }
	// a body (not the tenant) where it would come out in the hall
	bool Landing(double r)
	{
		Line l = RowLine(2, EVE);
		Vector2 n = Front(l), c = Mid(l) + n * (r + 32);
		let it = BlockThingsIterator.CreateFromPos(c.x, c.y, l.frontsector.floorplane.ZAtPoint(c), 128, 2 * r + 64, false);
		while (it.Next())
		{
			Actor b = it.thing;
			if (b == tenant || !b.bSolid || b.health <= 0) continue;
			if (abs(b.pos.x - c.x) < b.radius + r + 16 && abs(b.pos.y - c.y) < b.radius + r + 32) return true;
		}
		return false;
	}
	void Steer(bool whole)
	{
		Vector2 c = tenant.pos.xy;
		double r = tenant.radius;
		if (InGatehouse(c, EVE))
		{
			gatePhase = G_COMING;
			Line m = FarLine(2, EVE);
			Vector2 mid = Mid(m), n = Front(m), along = m.delta.Unit();
			Vector2 off = c - mid;
			double ahead = off dot n, side = off dot along;
			bool held = !whole || Landing(r);
			bool close = ahead < r + 72;
			if (close && abs(side) > 0.5 && !held) tenant.TryMove(c - along * clamp(side, -4, 4), 1);
			bool lined = abs(side) < 8 && close;
			Mute(held && (c - (mid + n * (r + 40))).Length() < 24);
			Lure(held || !lined ? mid + n * (r + 40) : mid - n * 100);
		}
		else if (gatePhase == G_WALL) WallTick(c, r);
		else if (InHall(c, EVE))
		{
			Line l = RowLine(2, EVE);
			Vector2 n = Front(l);
			double dist = (c - Mid(l)) dot n;
			if (Vacant()) burstKept = true;              // (the gate as a loop: the wall bursts at both times, for good: WallTick)
			if (gatePhase == G_COMING) { tenantFirstIn = level.maptime; if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant is through at t=%d (%d tics)", level.maptime, level.maptime - tenantAt); }
			if (gatePhase == G_COMING || gatePhase == G_ENTERING)
			{
				if (dist < r + 40)
				{
					gatePhase = G_ENTERING;
					Mute(false);
					Lure(Mid(l) + n * (r + 300));
					return;
				}
				tenant.bNoBlockMonst = false;
				if (Vacant() && !wallFallen)
				{
					gatePhase = G_WALL;
					wallSince = level.maptime;
					if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant turns to the bricked-up mouth at t=%d", level.maptime);
					return;
				}
				gatePhase = G_FREE;
				tenantClear = level.maptime;
				tenant.reactiontime = 0;
				tenant.speed = tenantSpeed;
				let pm = players[consoleplayer].mo;
				tenant.target = pm && pm.health > 0 ? pm : null;
				if (gateLure) gateLure.Destroy();
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant is wholly in at t=%d (%d tics after it came)", level.maptime, level.maptime - tenantAt);
			}
		}
	}

	// MAP27 (2026-12-22; PLAN.md, "MAP27: Doom's part follows its door, the full version, part 2", point 3): the wall is hers from
	// the moment she comes into the hall (burstKept), and falls before his eyes: wholly in, she turns to the bricked-up mouth
	// (from where she stands or, with no clear line to it, steered toward it, WALL_STEER tics at most), fires into it for
	// WALL_FIRE tics (her own gun, her own pictures; chips and dust fly from the bricks where it is struck), the wall falls at both times (BurstNow), and
	// only then she turns on him (G_FREE). Killed before that, the wall falls as she dies (HoleTick).
	const WALL_STEER = 105;
	const WALL_AIM = 20;           // (id's SpiderMastermind: her Missile state faces its target so long before it fires)
	const WALL_FIRE = 38;
	bool wallFallen;
	int wallSince, wallFireAt, wallShots, wallChips;     // (wallShots: tics seen in her firing states, the tests)
	Line EveMouth() { return L(EVE_MOUTH_ID); }
	// from p (z of her gun) is the mouth's face in sight, not too much from the side
	bool SeesMouth(Vector2 p, double z)
	{
		Line m = EveMouth();
		if (!m) return false;
		Vector2 n = Front(m), c = Mid(m), d = c - p;
		if ((p - c) dot n < 0.42 * d.Length()) return false;
		FLineTraceData ld;
		tenant.LineTrace(VectorAngle(d.x, d.y), d.Length() + 32, 0, TRF_THRUACTORS | TRF_ABSPOSITION, z, p.x, p.y, ld);
		return ld.HitType == TRACE_HitWall && ld.HitLine == m;
	}
	void WallTick(Vector2 c, double r)
	{
		Line m = EveMouth();
		if (!m) { Freed(); return; }
		if (!gateLure) gateLure = Actor.Spawn("AjarLure", tenant.pos);
		Vector2 n = Front(m), mid = Mid(m);
		tenant.bJustHit = false;
		if (!wallFireAt)
		{
			if (!SeesMouth(c, tenant.pos.z + 48) && level.maptime - wallSince < WALL_STEER)
			{
				Mute(false);
				Lure(mid + n * 330);
				return;
			}
			wallFireAt = level.maptime;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant fires at the mouth from t=%d, %d tics after it was in, at (%.0f,%.0f), its line %s", level.maptime, level.maptime - wallSince, c.x, c.y, SeesMouth(c, tenant.pos.z + 48) ? "clear" : "not clear");
		}
		int t = level.maptime - wallFireAt;
		gateLure.SetOrigin((mid + n * 2, level.PointInSector(mid + n * 2).floorplane.ZAtPoint(mid)), false);
		tenant.target = gateLure;
		tenant.speed = 0;
		tenant.angle = VectorAngle(mid.x - c.x, mid.y - c.y);
		if (!tenant.InStateSequence(tenant.CurState, tenant.MissileState)) tenant.SetState(tenant.MissileState);
		if (t >= WALL_AIM)
		{
			wallShots++;
			if (t % 3 == 0) Struck(m, n, mid);
		}
		if (t < WALL_AIM + WALL_FIRE) return;
		BurstNow();
		Freed();
	}
	// the bricks struck: chips and a puff of dust off the face, the sound there
	void Struck(Line m, Vector2 n, Vector2 mid)
	{
		Vector2 along = m.delta.Unit();
		double z = level.PointInSector(mid + n * 4).floorplane.ZAtPoint(mid);
		for (int k = 0; k < 2; k++)
		{
			Vector3 p = (mid + along * frandom[ajwall](-52, 52) + n * 2, z + frandom[ajwall](18, 112));
			let pf = Actor.Spawn("AjarWallPuff", p);
			Actor.Spawn("BulletPuff", p + (n * 4, 0));     // (id's own spark, bright)
			if (pf && k == 0) pf.A_StartSound("doors/dr2_clos", CHAN_BODY, CHANF_OVERLAP, 0.45, ATTN_NORM, frandom[ajwall](1.7, 2.2));
			for (int q = 0; q < 2; q++)
			{
				let ch = Actor.Spawn("AjarWallChip", p);
				if (!ch) continue;
				ch.vel = (n * frandom[ajwall](2, 6) + along * frandom[ajwall](-3, 3), frandom[ajwall](0, 5));
				ch.frame = random[ajwall](0, 1);
				wallChips++;
			}
		}
	}
	void Freed()
	{
		gatePhase = G_FREE;
		tenantClear = level.maptime;
		tenant.reactiontime = 0;
		tenant.speed = tenantSpeed;
		let pm = players[consoleplayer].mo;
		tenant.target = pm && pm.health > 0 ? pm : null;
		tenant.SetState(tenant.SeeState);
		if (gateLure) gateLure.Destroy();
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant is wholly in at t=%d (%d tics after it came)", level.maptime, level.maptime - tenantAt);
	}

	// --- AFTER follows the eve: the burst wall -------------------------------------------------------------------
	// a player AFTER with any of his box in the hole or the pocket (map_hinge.HOLE, POCKET: x 448..736, y -3472..-3216;
	// MAP27, map_vacant.HOLE, POCKET: x 1984..2304, y -656..-272)
	// MAP27 (the dressing as HoleTick lays it): the lab's 6, MAP27's 4 more rubble and the glow
	int HoleDressWant() { return Vacant() ? 11 : 6; }
	// MAP27: the pocket and the hole lit warm while burst (The Chasm's red), as built when whole (map_vacant.pocket)
	Array<int> pocketWas;
	void PocketLit(Sector hole, bool burst)
	{
		Sector pk = level.PointInSector(hole.centerspot + (160, 0));
		if (!pk || pk == hole) return;
		if (pocketWas.Size() < 2) { pocketWas.Push(pk.lightlevel); pocketWas.Push(hole.lightlevel); }
		pk.SetLightLevel(burst ? POCKET_LIT : pocketWas[0]);
		hole.SetLightLevel(burst ? POCKET_LIT : pocketWas[1]);
		pk.SetColor(burst ? POCKET_COLOUR : Color(255, 255, 255));
		hole.SetColor(burst ? POCKET_COLOUR : Color(255, 255, 255));
	}
	const POCKET_LIT = 208;
	const POCKET_COLOUR = 0xFFB08A;
	// MAP27: each of the hole's two faces wears its broken picture on its outer side only, laid as the wall about it
	// lies (tools/gfx_hinge.py hole27: the hall's face AJGHOL27, a piece of id's line 827 at offset 144 under the hall's
	// ceiling; the pocket's face AJGHOL2P, the pocket's own wall from 0 under its ceiling), so that from either side the
	// wall runs unbroken up to the ragged edge (on both sides of one face the far one's edge showed through as a pale
	// column; one face alone left the other a plain rectangle). The hall's face is the one onto the sector of more lines.
	void HoleFaces27(Sector s, bool burst)
	{
		Line face = null;
		for (int k = 0; k < s.lines.Size(); k++)
		{
			Line l = s.lines[k];
			if (!l.backsector) continue;
			Sector o = l.frontsector == s ? l.backsector : l.frontsector;
			Sector fo = face ? (face.frontsector == s ? face.backsector : face.frontsector) : null;
			if (!face || o.lines.Size() > fo.lines.Size()) face = l;
		}
		TextureID none;
		none.SetNull();
		int n = 0;
		for (int k = 0; k < s.lines.Size(); k++)
		{
			Line l = s.lines[k];
			if (!l.backsector) continue;
			int outer = l.frontsector == s ? 1 : 0;
			Side sd = l.sidedef[outer];
			if (holeOff.Size() <= n) holeOff.Push(sd.GetTextureXOffset(Side.mid));
			l.sidedef[0].SetTexture(Side.mid, none);
			l.sidedef[1].SetTexture(Side.mid, none);
			if (burst) sd.SetTexture(Side.mid, TexMan.CheckForTexture(l == face ? "AJGHOL27" : "AJGHOL2P", TexMan.Type_Any));
			sd.SetTextureXScale(Side.mid, 128.0 / max(1.0, l.delta.Length()));
			sd.SetTextureXOffset(Side.mid, burst ? 0 : holeOff[n]);
			if (l == face && l.GetID(0) == MOUTH_ID)
			{
				// the hall's face: whole, the mouth bricked up (its upper, as the map has it at the start) and USE there
				// heard; burst, id's wall above the hole and nothing to USE
				sd.SetTexture(Side.top, TexMan.CheckForTexture(burst ? WALL27 : BRICK27, TexMan.Type_Any));
				l.special = burst ? 0 : 130;
				l.args[0] = burst ? 0 : MOUTH_ID;
			}
			n++;
		}
	}
	static bool PlayerBehindWall()
	{
		bool v = Vacant();
		double x0 = v ? 1984 : 448, x1 = v ? 2304 : 736, y0 = v ? -656 : -3472, y1 = v ? -272 : -3216;
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			if (!playeringame[i] || !players[i].mo) continue;
			let mo = players[i].mo;
			double x = mo.pos.x - SHIFT_X * AFTER, r = mo.radius;
			if (x + r > x0 && x - r < x1 && mo.pos.y + r > y0 && mo.pos.y - r < y1) return true;
		}
		return false;
	}
	// MAP27: before the bricked-up mouth AFTER, while the wall is whole, a small light of no colour (AjarMouthLight), so
	// that the paler patch is seen from across the dark hall; quieter than the burst hole's warm glow
	void MouthLightTick()
	{
		if (!Vacant() || holeBurst == !mouthLight) return;
		if (holeBurst) { mouthLight.Destroy(); mouthLight = null; return; }
		let it = level.CreateSectorTagIterator(HOLE_TAG);
		int i = it.Next();
		if (i < 0) return;
		Sector s = level.sectors[i];
		Vector2 p = s.centerspot + (-MOUTH_LIGHT_OUT, 0);
		mouthLight = Actor.Spawn("AjarMouthLight", (p, s.floorplane.ZAtPoint(s.centerspot) + 64));
	}
	const MOUTH_LIGHT_OUT = 40;
	void HoleTick()
	{
		MouthLightTick();
		bool burst = tenant && tenant.health > 0 && InHall(tenant.pos.xy, EVE);
		if (Vacant())      // (the gate as a loop: burst for good once the tenant came in: when she has shot it down, or is dead)
		{
			if (burstKept && !wallFallen && !(tenant && tenant.health > 0)) BurstNow();
			burst = wallFallen;
			EveHole();
		}
		if (burst == holeBurst) return;
		if (!burst && PlayerBehindWall())
		{
			holeStuck++;          // a player in the hole or the pocket behind it: it stays burst until he is out on the hall's side
			return;
		}
		let it = level.CreateSectorTagIterator(HOLE_TAG);
		int i = it.Next();
		if (i < 0) return;
		Sector s = level.sectors[i];
		double fz = s.floorplane.ZAtPoint(s.centerspot);
		double want = burst ? fz + HOLE_HIGH : fz;
		s.MoveCeiling(4096, s.ceilingplane.PointToDist(s.centerspot, want), -1, burst ? 1 : -1, false);
		if (abs(s.ceilingplane.ZAtPoint(s.centerspot) - want) > 0.01)
		{
			holeStuck++;          // a body in the hole: it stays open until that is out
			return;
		}
		holeBurst = burst;
		holeChanges++;
		if (Vacant()) HoleFaces27(s, burst);
		else
		{
			TextureID tx;
			if (burst) tx = TexMan.CheckForTexture("AJGHOLE", TexMan.Type_Any); else tx.SetNull();
			for (int k = 0; k < s.lines.Size(); k++)
			{
				Line l = s.lines[k];
				if (!l.backsector) continue;
				l.sidedef[0].SetTexture(Side.mid, tx);
				l.sidedef[1].SetTexture(Side.mid, tx);
				double sx = 96.0 / max(1.0, l.delta.Length());       // (AJGHOLE is 96 wide: across the hole's width; the lab's 1)
				l.sidedef[0].SetTextureXScale(Side.mid, sx);
				l.sidedef[1].SetTextureXScale(Side.mid, sx);
			}
		}
		for (int k = 0; k < holeDress.Size(); k++) if (holeDress[k]) holeDress[k].Destroy();
		holeDress.Clear();
		if (burst)
		{
			// rubble at its foot, both sides (more beyond), and the tenant's bones in the pocket
			static const double dx[] = { -18, -26, 40, 52, 30 };
			static const double dy[] = { 18, -26, 28, -30, 0 };
			for (int k = 0; k < 5; k++)
			{
				Vector2 p = s.centerspot + (dx[k], dy[k]);
				let rb = Actor.Spawn("AjarGateRubble", (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
				if (rb) { rb.frame = k % 2; rb.angle = 180; holeDress.Push(rb); }
			}
			Vector2 b = s.centerspot + (112, 0);
			// (old bones: the tenant lived and died in the ten years between, so in after.zs's tint for what lies dead years
			// on AFTER (AjarDustAfter: grey-brown, no blood left; then.zs's AjarDust came out a pale blur in the lit pocket);
			// Vadim, 2026-12-08: "After 10 years mastermind's corpse is still fresh?")
			// (MAP27 since 2026-12-22: AjarDried, ten years as all its old corpses)
			bonesHome = b;
			let bones = Actor.Spawn("AjarGateBones", (b, level.PointInSector(b).floorplane.ZAtPoint(b)));
			if (bones) { bones.angle = 30; bones.A_SetTranslation(Vacant() ? 'AjarDried' : 'AjarDustAfter'); holeDress.Push(bones); }
			if (Vacant())
			{
				// MAP27: the secret's one sign, seen from across the dark hall: rubble spilt a little way into the hall, and
				// a warm light out of the hole (the pocket lit in The Chasm's manner) falling on the hall's floor before it
				static const double sx27[] = { -52, -78, -64, -104 };
				static const double sy27[] = { 44, -14, -56, 22 };
				for (int k = 0; k < 4; k++)
				{
					Vector2 p = s.centerspot + (sx27[k], sy27[k]);
					let rb = Actor.Spawn("AjarGateRubble", (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
					if (rb) { rb.frame = (k + 1) % 2; rb.angle = 180; holeDress.Push(rb); }
				}
				Vector2 g = s.centerspot + (-28, 0);      // (in front of the hole, on the hall's side: lit from behind, the hole's
				                                           // picture took the light and id's wall about it did not, a pale patch)
				let glow = Actor.Spawn("AjarHoleGlow", (g, s.floorplane.ZAtPoint(s.centerspot) + 48));
				if (glow) holeDress.Push(glow);
			}
		}
		if (Vacant()) PocketLit(s, burst);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the wall AFTER %s at t=%d", burst ? "burst" : "whole", level.maptime);
	}


	// --- MAP27: the gate's company, the burst for good (2026-12-21; PLAN.md "MAP27: Doom's part follows its door") ------
	// A leaf hung on the eve has its ordinary old self AFTER (then.zs OldHang), in the gate's old age (OldLeaf), open. Once
	// Doom is out (map27.zs DoomBreaksOut) The Chasm's dwellers' AFTER twins stand in the gatehouse AFTER (AfterCompany) and come out
	// at him the first time he has a hung leaf in clear sight within FOUND_NEAR, once in the level; on the eve four come out
	// of the leaf he hung (EveCompanyTick). The tenant's coming into the hall bursts the pocket's wall for good at both times
	// (BurstNow; the eve's hole EVE_HOLE_TAG opened, EveHole; AFTER's as HoleTick lays it) and the eve's hall goes darker.
	const EVE_HOLE_TAG = 956;      // (tools/map_vacant.py EVE_HOLE_TAG)
	const EVE_MOUTH_H = 128;
	const FOUND_NEAR = 512;
	bool burstKept, eveHoleOpen, afterCompanyLoose;
	int burstAt, companyMade, companyTries, companyDropped, afterCompanyMade, afterCompanyLet, hallDarkened;
	Array<Actor> afterOwn;
	Vector2 bonesHome, tenantRest;      // the tenant's bones in the pocket; where its corpse came to rest on the eve
	bool tenantRestKnown;
	int bonesMoves;                     // (the tests)

	// Doom is out (map27.zs DoomBreaksOut): The Chasm's dwellers AFTER come behind the leaves; the old selves of the colour doors
	// show id's doors from now on
	void DoomIsOut()
	{
		AfterCompany();
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.frame && IsHinge(d)) ShowDoor(d);
	}
	// The gate's company AFTER: "the gate has moved them across" (2026-12-21, Vadim: "It looks a little bit strange that
	// monsters in doom world are exactly the same in THE EVE and AFTER"). The eve's Chasm keeps its dwellers; AFTER's
	// Chasm holds nothing living: the AFTER twins of the dwellers (map27.zs Twins, monA) stand from the first tic in the
	// gatehouse AFTER before the leaves' far sides, each within its leaf's 128 so that it can pass it, the big ones
	// nearest, flyers at more than one height where the floor is full (PlaceAtGate). They are held (Hold: still in their
	// spawn state, no look, no sound heard; a hit wakes one as any of id's monsters) until the line's moment
	// (FoundGateTick), then let loose at him through the gate. The twin rule as before (map27.zs WorldThingDied): a dweller
	// killed on the eve takes its twin away unseen wherever it stands, counted once, its old corpse lying AFTER in The
	// Chasm where the eve's came to rest; one killed AFTER changes nothing on the eve.
	void AfterCompany()
	{
		let lv = Map27.Get();
		if (!lv) return;
		Array<Actor> todo;
		for (int pass = 0; pass < 2; pass++)          // the big ones first, nearest the leaves
			for (int i = 0; i < lv.monA.Size(); i++)
			{
				Actor a = lv.monA[i];
				if (a && a.health > 0 && (a.radius > 20) == (pass == 0)) todo.Push(a);
			}
		for (int i = 0; i < todo.Size(); i++)
		{
			Actor a = todo[i];
			bool nbm = a.bNoBlockMonst;
			a.bNoBlockMonst = true;          // (the far sides' recesses block monsters: these come through)
			if (!PlaceAtGate(a))
			{
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: %s %d found no place in the gatehouse AFTER: left in The Chasm", a.GetClassName(), i);
				a.bNoBlockMonst = nbm;
				continue;
			}
			Hold(a);
			afterOwn.Push(a);
			afterCompanyMade++;
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the gate's company AFTER: %d of The Chasm's %d twins moved into the gatehouse", afterCompanyMade, lv.monA.Size());
	}
	// a place before a far side AFTER, in its leaf's width, free (no wall, no other body), under the ceiling
	bool PlaceAtGate(Actor a)
	{
		static const int order[] = { 2, 1, 3 };
		static const double off[] = { 0, -32, 32 };
		Vector3 was = a.pos;
		double hw = max(0.0, 64 - a.radius - 4);
		for (double d = 64 + a.radius; d <= 480; d += 2 * a.radius + 8)
			for (int j = 0; j < 3; j++)
				for (int q = 0; q < 3; q++)
				{
					Line m = FarLine(order[j], AFTER);
					if (!m) continue;
					Vector2 nv = Front(m), along = (-nv.y, nv.x), p = Mid(m) + nv * d + along * clamp(off[q], -hw, hw);
					if (q > 0 && hw < 8) continue;
					Sector sec = level.PointInSector(p);
					if (!InGatehouse(p, AFTER)) continue;
					double fz = sec.floorplane.ZAtPoint(p), cz = sec.ceilingplane.ZAtPoint(p);
					for (double up = 0; up <= (a.bFloat ? 160 : 0); up += 64)
					{
						double z = fz + up;
						if (z + a.height > cz - 4) break;
						a.SetOrigin((p, z), false);
						if (a.TestMobjLocation()) { a.angle = VectorAngle(-nv.x, -nv.y); a.vel = (0, 0, 0); return true; }
					}
				}
		a.SetOrigin(was, false);
		return false;
	}
	static void Hold(Actor a)
	{
		a.target = null;
		a.SetState(a.SpawnState);
		a.tics = -1;
	}
	// the company's moment: he stands AFTER with a hung leaf of the gate (an old self of the found gate, or a leaf hung
	// there) in clear sight within FOUND_NEAR; once in the level (afterCompanyLoose is saved). Or before it, if he comes
	// into the gatehouse AFTER by another way (they would stand still before him otherwise)
	void FoundGateTick()
	{
		let mo = players[consoleplayer].mo;
		if (!mo || afterCompanyLoose || Map27.StillHouse()) return;
		if (!when || when.TimeOf(mo.pos.xy) != AFTER) return;
		if (InGatehouse(mo.pos.xy, AFTER)) { LetLoose(mo); return; }
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (!d.frame || !LeafK(Num(d)) || d.bInvisible || when.TimeOf(d.pos.xy) != AFTER) continue;
			if (mo.Distance2D(d) <= FOUND_NEAR && mo.CheckSight(d, SF_IGNOREVISIBILITY)) { LetLoose(mo); return; }
		}
	}
	// The tenant's bones AFTER (2026-12-21, Vadim killed it in the eve's hall: "the corpse is still inside pocket (it's
	// not the place where she was actually killed)"): killed on the eve, its old remains lie AFTER at the twin of the spot
	// where its corpse came to rest on the eve (followed each tic, as map27.zs does for The Chasm's dwellers), nudged to
	// the nearest open floor of the hall if that spot is none; not killed, they lie in the pocket (it lived on and died
	// in its lair). The same AjarGateBones of the hole's dressing (HoleTick), moved.
	void GateBonesTick()
	{
		if (tenant && tenant.health <= 0) { tenantRest = tenant.pos.xy; tenantRestKnown = true; }
		Actor bones = null;
		for (int k = 0; k < holeDress.Size(); k++) if (holeDress[k] is "AjarGateBones") bones = holeDress[k];
		if (!bones) return;
		Vector2 want = tenantRestKnown ? BonesAfter(tenantRest) : bonesHome;
		if ((bones.pos.xy - want).Length() < 0.5) return;
		bones.SetOrigin((want, level.PointInSector(want).floorplane.ZAtPoint(want)), false);
		bonesMoves++;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the tenant's bones AFTER at (%.0f, %.0f)%s", want.x, want.y, tenantRestKnown ? " (killed on the eve)" : " (the pocket)");
	}
	// the eve's p ten years on, AFTER: in the hall's open floor, else the nearest such point (rings of 32)
	Vector2 BonesAfter(Vector2 p)
	{
		Vector2 q = p + (SHIFT_X * (AFTER - EVE), 0);
		if (OpenFloor(q)) return q;
		for (double r = 32; r <= 1024; r += 32)
			for (int k = 0; k < 16; k++)
			{
				Vector2 c = q + (cos(k * 22.5), sin(k * 22.5)) * r;
				if (OpenFloor(c)) return c;
			}
		return bonesHome;
	}
	bool OpenFloor(Vector2 p)
	{
		if (!InHall(p, AFTER) || !level.IsPointInLevel((p, 0))) return false;
		Sector s = level.PointInSector(p);
		return s && s.ceilingplane.ZAtPoint(p) - s.floorplane.ZAtPoint(p) >= 56;
	}
	void LetLoose(Actor mo)
	{
		if (afterCompanyLoose) return;
		afterCompanyLoose = true;
		for (int i = 0; i < afterOwn.Size(); i++)
		{
			Actor a = afterOwn[i];
			if (!a || a.health <= 0) continue;
			if (!(mo.player.cheats & CF_NOTARGET)) { a.target = mo; a.SetState(a.SeeState); }
			afterCompanyLet++;
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the gate's company let loose at t=%d at (%.0f, %.0f): %d", level.maptime, mo.pos.x, mo.pos.y, afterCompanyLet);
	}
	// the tenant is in the hall: the wall bursts at both times, for good
	void BurstNow()
	{
		burstKept = wallFallen = true;
		burstAt = level.maptime;
		let mo = players[consoleplayer].mo;
		if (mo) mo.A_Quake(6, 35, 0, 8192, "");
		S_StartSound("world/barrelx", CHAN_AUTO, 0, 1.0, ATTN_NONE);
		// the eve's hall goes darker
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (!InHall(s.centerspot, EVE)) continue;
			s.SetLightLevel(max(72, s.lightlevel - 72));
			hallDarkened++;
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the wall bursts for good at t=%d (the eve's hall darker: %d sectors)", level.maptime, hallDarkened);
	}
	void EveHole()
	{
		if (!wallFallen || eveHoleOpen) return;
		let it = level.CreateSectorTagIterator(EVE_HOLE_TAG);
		int i = it.Next();
		if (i < 0) return;
		Sector s = level.sectors[i];
		double fz = s.floorplane.ZAtPoint(s.centerspot), want = fz + EVE_MOUTH_H;
		s.MoveCeiling(4096, s.ceilingplane.PointToDist(s.centerspot, want), -1, 1, false);
		if (abs(s.ceilingplane.ZAtPoint(s.centerspot) - want) > 0.01) return;
		eveHoleOpen = true;
		Line m = EveMouth();
		if (m)                         // (the hall's wall over the hole, and nothing to USE)
		{
			m.sidedef[0].SetTexture(Side.top, TexMan.CheckForTexture(EVE_WALL27, TexMan.Type_Any));
			m.special = 0;
			m.args[0] = 0;
		}
		static const double dx[] = { -18, -26, 40, 52, 30, -52, -78, -64 };
		static const double dy[] = { 18, -26, 28, -30, 0, 44, -14, -56 };
		for (int k = 0; k < 8; k++)
		{
			Vector2 p = s.centerspot + (dx[k], dy[k]);
			let rb = Actor.Spawn("AjarGateRubble", (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
			if (rb) { rb.frame = k % 2; rb.angle = 180; }
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the eve's wall burst at t=%d", level.maptime);
	}
	// Doom comes out of the leaf he hung (map27.zs DoomBreaksOut): two imps and two demons walk out of it on the eve, one
	// after another from a second on (2026-12-22; until then they came by teleport fog before its frame). As it hangs they
	// stand in the gatehouse beside that leaf's far side, where he does not see them through the open leaf (HideAt, Seen);
	// each walks before the opening, through it, clear of the frame and a little aside (Map27.March, by hand), then it is a monster as any
	// other. One he hurts on the way, or stands before, is let go where it is and finds him as Ajar's monsters do, through the
	// door (eveOwn: Map27.KeepsIn). The leaf taken down meanwhile: those still in the gatehouse are let go there. If one
	// finds no place beside the far side, it comes by the fog before the frame as before (FogOne).
	const COMPANY = 4;
	const EVE_FIRST = 35; const EVE_NEXT = 25;
	Array<Actor> eveOwn;                // the four, once made
	Array<int> eveStep, eveStuck;       // each: 0 waits, 1 to before the opening, 2 into it, 3 out before the frame, 4 let go
	int companyThrough, companyFog;       // (the tests: walked through; came by fog)
	clearscope static string EveKind(int k) { return k % 2 ? "Demon" : "DoomImp"; }
	// does he see a body of radius r at p through the far side fa, whose leaf hangs in the frame line fr?
	static bool Seen(Vector2 p, double r, Line fr, Line fa, Actor mo)
	{
		Vector2 n1 = Front(fr), n2 = Front(fa), m1 = Mid(fr), m2 = Mid(fa);
		Vector2 r1 = (-n1.y, n1.x), r2 = (n2.y, -n2.x);          // (his right as he looks in; the same beyond)
		double d = (mo.pos.xy - m1) dot n1, side = (mo.pos.xy - m1) dot r1, half = fa.delta.Length() / 2 + 4;
		if (d <= 0) return false;                                // (behind the frame's wall)
		for (int k = 0; k < 4; k++)
		{
			Vector2 q = p + ((k & 1) ? r : -r, (k & 2) ? r : -r) - m2;
			double deep = q dot n2, lat = q dot r2;
			if (deep <= 0) continue;
			if (abs(side + (lat - side) * d / (d + deep)) < half) return true;
		}
		return false;
	}
	bool HideAt(Actor a, Line fr, Line fa, Actor mo)
	{
		Vector2 n = Front(fa), t = (-n.y, n.x), best;
		double cost = 1e9;
		for (int side = -1; side <= 1; side += 2)
			for (double lat = 64 + a.radius + 8; lat <= 560; lat += 16)
				for (double deep = a.radius + 4; deep <= 440; deep += 16)
				{
					if (lat + deep >= cost) break;
					Vector2 p = Mid(fa) + n * deep + t * side * lat;
					if (!InGatehouse(p, EVE) || Seen(p, a.radius, fr, fa, mo)) continue;
					a.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
					if (!a.TestMobjLocation()) continue;
					best = p;
					cost = lat + deep;
				}
		if (cost > 1e8) return false;
		a.SetOrigin((best, level.PointInSector(best).floorplane.ZAtPoint(best)), false);
		a.angle = VectorAngle(-n.x, -n.y);
		return true;
	}
	void EveCompanyTick()
	{
		let lv = Map27.Get();
		if (!lv || !lv.doomOut) return;
		let mo = players[consoleplayer].mo;
		let ol = AjarDoor(lv.outLeaf);
		int k = ol ? LeafK(Num(ol)) : 0;
		Line fa = k ? FarLine(k, EVE) : null;
		if (!eveOwn.Size())
		{
			Line fr = L(lv.outFrame);
			for (int i = 0; i < COMPANY; i++)
			{
				Actor a = null;
				if (fa && fr && mo)
				{
					Vector2 p = Mid(fa) + Front(fa) * 200;
					a = Actor.Spawn(EveKind(i), (p, level.PointInSector(p).floorplane.ZAtPoint(p)));
					if (a && !HideAt(a, fr, fa, mo)) { a.ClearCounters(); a.Destroy(); a = null; }
				}
				if (a)
				{
					Map27.ByHand(a);
					a.bNoBlockMonst = true;           // (the far sides and the row block monsters: these come through)
					a.bSolid = false;                 // (past each other to before the opening; solid from there)
					companyMade++;
					if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the company %d (%s) waits beside the far side of leaf %d at (%.0f,%.0f), for frame %d", i + 1, a.GetClassName(), k, a.pos.x, a.pos.y, lv.outFrame);
				}
				eveOwn.Push(a); eveStep.Push(0); eveStuck.Push(0);
			}
		}
		AjarFrame hung = ol ? ol.frame : null;
		Line fr = hung ? L(hung.args[0]) : null;
		for (int i = 0; i < COMPANY; i++)
		{
			Actor a = eveOwn[i];
			if (a && eveStep[i] < 4) Map27.NoSense(a);
			if (level.maptime < lv.doomOutAt + EVE_FIRST + EVE_NEXT * i) continue;
			if (!a) { if (eveStep[i] == 0 && FogOne(i, lv.outFrame)) eveStep[i] = 4; continue; }
			if (a.health <= 0) continue;
			if (eveStep[i] == 4)
			{
				if (a.bNoBlockMonst && !InGatehouse(a.pos.xy, EVE) && !(fr && BoxNear(a, fr, 0))) a.bNoBlockMonst = false;
				continue;
			}
			bool inside = InGatehouse(a.pos.xy, EVE);
			bool go = !Map27.StillByHand(a) || !fa || !fr || eveStuck[i] > (eveStep[i] == 3 ? 6 : i > 0 && eveOwn[i - 1] && eveOwn[i - 1].health > 0 && fr && (eveOwn[i - 1].pos.xy - Mid(fr)).Length() < 128 ? 175 : 35);
			if (!go)
			{
				if (eveStep[i] == 0) { if (i > 0 && eveOwn[i - 1] && eveOwn[i - 1].health > 0 && eveStep[i - 1] < 3) continue; eveStep[i] = 1; }
				Vector2 n = Front(fa);
				int st = eveStuck[i];
				bool clear = i == 0 || !eveOwn[i - 1] || eveOwn[i - 1].health <= 0 || eveStep[i - 1] == 4;      // (one after another)
				if (eveStep[i] == 1 && Map27.March(a, Mid(fa) + n * (a.radius + 24), st) && clear) { eveStep[i] = 2; a.bSolid = true; }
				else if (eveStep[i] == 2 && inside) Map27.March(a, a.pos.xy - n * 64, st);
				else if (eveStep[i] == 2) { eveStep[i] = 3; companyThrough++; if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the company %d (%s) through the leaf into frame %d at t=%d at (%.0f,%.0f)", i + 1, a.GetClassName(), hung.args[0], level.maptime, a.pos.x, a.pos.y); }
				if (eveStep[i] == 3)
				{
					// clear of the frame, then off to one side, out of the next one's way
					static const double aside[] = { -76, 76, -150, 150 };
					Vector2 fn = Front(fr), off = a.pos.xy - Mid(fr);
					double out_ = off dot fn, clr = a.radius + 28;
					if (out_ < clr - 1) Map27.March(a, a.pos.xy + fn * 64, st);
					else go = Map27.March(a, Mid(fr) + fn * (clr + 56) + (-fn.y, fn.x) * aside[i], st);
				}
				eveStuck[i] = st;
			}
			if (!go) continue;
			if (eveStep[i] < 3 && CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the company %d (%s) let go in the gatehouse at (%.0f,%.0f), step %d, stuck %d", i + 1, a.GetClassName(), a.pos.x, a.pos.y, eveStep[i], eveStuck[i]);
			eveStep[i] = 4;
			a.bSolid = true;
			Map27.LetGo(a);
			if (a.target) a.A_StartSound(a.SeeSound, CHAN_VOICE);
		}
	}
	// (the fallback) one before the frame by teleport fog, where there is room for it
	bool FogOne(int k, int frame)
	{
		static const double side[] = { -34, 34, 0, -70, 70 };
		Line l = L(frame);
		if (!l) return true;
		Vector2 n = Front(l), t = l.delta.Unit();
		double z = l.frontsector.floorplane.ZAtPoint(Mid(l));
		for (int q = 0; q < 20; q++)
		{
			Vector2 p = Mid(l) + n * (72 + 60 * (q / 5)) + t * side[(q + 2 * k) % 5];
			if (!level.IsPointInLevel((p, z))) continue;
			double fz = level.PointInSector(p).floorplane.ZAtPoint(p);
			if (abs(fz - z) > 24) continue;
			let a = Actor.Spawn(EveKind(k), (p, fz));
			if (!a) continue;
			if (!a.TestMobjLocation() || !a.CheckPosition(p)) { a.ClearCounters(); a.Destroy(); continue; }
			companyFog++;
			a.angle = VectorAngle(n.x, n.y);
			Actor.Spawn("TeleportFog", (p, a.pos.z));
			let mo = players[consoleplayer].mo;
			if (mo && mo.health > 0 && !(mo.player.cheats & CF_NOTARGET)) { a.target = mo; a.SetState(a.SeeState); }
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info gate: the company %d (%s) by fog before frame %d at t=%d at (%.0f,%.0f)", k + 1, a.GetClassName(), frame, level.maptime, p.x, p.y);
			return true;
		}
		if (++companyTries > 175) { companyTries = 0; companyDropped++; return true; }
		return false;
	}

}

// MAP27: the light out of the burst wall's hole (HoleTick spawns it in the hole while burst): warm, The Chasm's red,
// reaching the hall's floor before the hole. (The light is attached again now and then: a saved game keeps the actor.)
class AjarHoleGlow : Actor
{
	Default { Radius 2; Height 2; +NOGRAVITY +NOBLOCKMAP +NOINTERACTION +DONTSPLASH }
	States { Spawn: TNT1 A -1; Stop; }
	override void Tick()
	{
		super.Tick();
		if (level.maptime % 35 == 1 || GetAge() < 2) A_AttachLight('glow', DynamicLight.PointLight, 0xFF6A38, 240, 240, 0, (0, 0, 0));
	}
}

// MAP27: the light before the bricked-up mouth AFTER while the wall is whole (MouthLightTick): no colour, small and dim
// beside the burst hole's AjarHoleGlow (attached again now and then: a saved game keeps the actor)
class AjarMouthLight : Actor
{
	const COLOUR = 0x8C8880;
	const RADIUS = 112;
	Default { Radius 2; Height 2; +NOGRAVITY +NOBLOCKMAP +NOINTERACTION +DONTSPLASH }
	States { Spawn: TNT1 A -1; Stop; }
	override void Tick()
	{
		super.Tick();
		if (level.maptime % 35 == 1 || GetAge() < 2) A_AttachLight('glow', DynamicLight.PointLight, COLOUR, RADIUS, RADIUS, 0, (0, 0, 0));
	}
}

// The brass numeral over a hinge door's own room's mouth, on the eve (spawned by AjarHingePlates).
class AjarHingePlate : Actor
{
	Default { Radius 4; Height 28; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States
	{
	Spawn:
		AJHP A -1;
		Stop;
	Leaves:                    // only so that these sprites are loaded
		AJH1 A -1;
		AJH2 A -1;
		AJH3 A -1;
		AJH4 A -1;
		AJH5 A -1;
		AJH6 A -1;
		AJH7 A -1;
		AJH8 A -1;
		AJH9 A -1;
		AJHP ABCD -1;
		AJFA A -1;             // (the Flip: tools/gfx_hinge.py make_flip)
		AJFB A -1;
		AJFC A -1;
		AJFD A -1;
		AJFE A -1;
		AJFG A -1;
		AJFH A -1;             // (MAP27's Flip: GREEN and PINK)
		AJFI A -1;
		AJFK A -1;
		AJFV A -1;
		AJFW A -1;
		AJFX A -1;
		AJGA A -1;             // (the gate lab: tools/gfx_hinge.py make_gate)
		AJGB A -1;
		AJGC A -1;
		AJGD A -1;             // (MAP27 AFTER, the gate's old age: OldLeaf; tools/gfx_gate27.py)
		AJGI A -1;
		AJGW A -1;
		Stop;
	}
}

// At load: the plates over the mouths on the eve (each 2 into the own room, its top 4 under the opening's). The hinge lab
// only: MAP27 has no plates (on Refueling Base, 2026-12-05: no numerals anywhere in it); its MAPINFO does not name this
// handler, and the level is passed by here as well.
class AjarHingePlates : EventHandler
{
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || AjarHinge.Vacant()) return;
		bool both = false;
		for (int k = 0; k < (both ? 2 : 1) * AjarHinge.DOORS; k++)
		{
			int n = k % AjarHinge.DOORS + 1;
			if (both && n >= AjarHinge.NIGHT_DOOR) continue;     // (doors 4 and 5 have no doorway of their own)
			let it = level.CreateLineIdIterator(k < AjarHinge.DOORS ? AjarHinge.FarId(n, AjarHinge.EVE) : AjarHinge.FrameId(n, AjarHinge.EVE));
			int i = it.Next();
			if (i < 0) continue;
			Line x = level.lines[i];
			Vector2 mid = (x.v1.p + x.v2.p) / 2;
			Vector2 outward = (x.delta.y, -x.delta.x).Unit();      // the front: the own room
			Sector s = x.backsector;
			double top = s.ceilingplane.ZAtPoint(s.centerspot);
			let p = Actor.Spawn("AjarHingePlate", (mid + outward * 2, top - 32));
			if (!p) continue;
			p.frame = n - 1;
			p.angle = VectorAngle(outward.x, outward.y);
		}
	}
}

// The gate lab (AjarHinge, the gate): a post at a seam of the row out of order (made hidden and not solid at the first
// tic; AjarHinge.GatePosts stands it up), the tenant (Doom II's spider mastermind as id made it; its own class so that
// rule T and then.zs know it), its bones AFTER and the rubble of the burst wall.
class AjarGatePost : Actor
{
	// a body, not a card: an iron post 16 by 16 by 128, its four faces the post's picture (AJGP) as wall sprites round it
	// (AjarGatePostSide), shown and hidden with it (AjarHinge.GatePosts sets bInvisible, bSolid)
	Array<Actor> faces;
	Default { Radius 8; Height 128; +SOLID +NOGRAVITY +DONTTHRUST +NOTELEPORT +NOBLOOD +DONTSPLASH }
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	Card:                      // only so that the sprite is loaded
		AJGP A -1;
		Stop;
	}
	override void Tick()
	{
		Super.Tick();
		if (!faces.Size())
		{
			for (int k = 0; k < 4; k++)
			{
				double a = 90 * k;
				let f = Actor.Spawn("AjarGatePostSide", pos + (AngleToVector(a, radius), 0));
				if (f) { f.angle = a; faces.Push(f); }
			}
		}
		for (int k = 0; k < faces.Size(); k++) if (faces[k] && faces[k].bInvisible != bInvisible) faces[k].bInvisible = bInvisible;
	}
}

class AjarGatePostSide : Actor
{
	Default { Radius 8; Height 128; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +NOINTERACTION +DONTSPLASH +NOTELEPORT }
	States
	{
	Spawn:
		AJGP A -1;
		Stop;
	}
}

class AjarGateTenant : SpiderMastermind
{
}

// the bricks of the bricked-up mouth as she shoots it down (AjarHinge.Struck): a chip and a puff of brick dust
class AjarWallChip : Actor
{
	Default { Radius 2; Height 2; Gravity 0.7; Scale 0.9; +NOBLOCKMAP +NOTELEPORT +DROPOFF +DONTSPLASH +CANNOTPUSH }
	States { Spawn: AJWC AB -1; Stop; }
	override void Tick() { Super.Tick(); if (pos.z <= floorz) vel.xy *= 0.7; if (GetAge() > 175) Destroy(); }
}
class AjarWallPuff : Actor
{
	Default { Radius 2; Height 2; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION Scale 2; RenderStyle "Translucent"; Alpha 0.85; }     // (seen from across the hall)
	States { Spawn: AJWK A 5; AJWK B 7; AJWK C 9; Stop; }
	override void Tick() { Super.Tick(); SetOrigin(pos + (0, 0, 0.5), true); }
}

class AjarGateBones : Actor
{
	Default { Radius 64; Height 16; +NOBLOCKMAP +MOVEWITHSECTOR +DONTSPLASH }
	States
	{
	Spawn:
		SPID S -1;
		Stop;
	}
}

class AjarGateRubble : Actor
{
	Default { Radius 16; Height 8; +NOBLOCKMAP +MOVEWITHSECTOR +DONTSPLASH }
	States
	{
	Spawn:
		AJGR A -1;
		Stop;
	Other:
		AJGR B -1;
		Stop;
	}
}
