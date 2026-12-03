// MAP25's AFTER, its looks (PLAN.md, "Look: MAP25's AFTER, the board (2026-12-03; nothing chosen yet)"; tools/look25_after.py
// places these, tools/gfx_look25_after.py draws their sprites). Only a build with AFTER's look (AJAR_AFTER25 not 0, or a
// group of the table MIX_AFTER not 0) places any; a map without them is as it was.
//   args[1] 0  a picture that survives AFTER on its wall: a wall sprite (its angle away from the wall), its top at
//              its height over the floor; args[0] the picture's number: sprite SPRS[args[0] / 26], frame args[0] % 26.
//              Not solid, not shot, no tid, counted for nothing
//   args[1] 1  a marker: the colour door args[0] (BLUE) wears its eighty-year look (AJ0<colour>) wherever it is
//              (AjarDoor.Show). Look only: it is the colour door it was (IsOld false: taken and hung as any)
//   args[1] 2  a marker: the frame whose line id is args[0] shows AJ0FRAME, not AJFRAME, while empty (AjarHandler.Link)
class AjarDecorAfter25 : Actor
{
	static const name SPRS[] = { 'AJ0P', 'AJ0Q', 'AJ0R', 'AJ0S' };
	static const name AGED[] = { 'AJ01', 'AJ01', 'AJ02', 'AJ03', 'AJ04', 'AJ05', 'AJ06' };
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
		+WALLSPRITE
	}
	States
	{
	Spawn:
		AJ0P A -1;
		Stop;
	Sprites:           // only so that these sprites are loaded
		AJ0Q A -1;
		AJ0R A -1;
		AJ0S A -1;
		AJ01 A -1;
		AJ02 A -1;
		AJ03 A -1;
		AJ04 A -1;
		AJ05 A -1;
		AJ06 A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[1] != 0) { bInvisible = true; return; }
		sprite = GetSpriteIndex(SPRS[clamp(args[0] / 26, 0, SPRS.Size() - 1)]);
		frame = args[0] % 26;
	}

	// AjarDoor.Show: the sprite colour door c wears, `spr` if no marker says otherwise
	static SpriteID DoorSprite(int c, SpriteID spr)
	{
		let it = ThinkerIterator.Create("AjarDecorAfter25");
		AjarDecorAfter25 d;
		while (d = AjarDecorAfter25(it.Next()))
			if (d.args[1] == 1 && d.args[0] == c && c >= 1 && c <= 6) return GetSpriteIndex(AGED[c]);
		return spr;
	}

	// AjarHandler.Link: the blank texture of an empty line `id` (a frame's AJFRAME AFTER aged)
	static string Blank(int id, string tex)
	{
		if (!(tex ~== "AJFRAME")) return tex;
		let it = ThinkerIterator.Create("AjarDecorAfter25");
		AjarDecorAfter25 d;
		while (d = AjarDecorAfter25(it.Next()))
			if (d.args[1] == 2 && d.args[0] == id) return "AJ0FRAME";
		return tex;
	}
}

// === MAP25's AFTER look board (MODE=20; tools/board25a_shots.sh, tools/smoke_MAP25_20.cfg, _20b.cfg) ==================
// Each view twice: first every view AFTER (THEN open, the machine running: as the tour's AfterViews), then every view's
// NOW twin (the same camera at NOW's x, every region taken). A view every 70 tics from tic 20. BVIEWS: (x NOW, y,
// angle, pitch, state): state 0 as the tour's, 1 D5 shut THEN (a Doom door AFTER), 2 DN shut THEN (the brass frame
// AFTER uncovered). tools/board25a_views.py names them and gives each its group (keep the two in step).
extend class OpenDoorTest
{
	static const double BVIEWS[] = {
		// AVIEWS' AFTER views (half25.zs), in its order
		1152, 1960, 90, 0, 0,          // 0 out of the doorway: the machine hall
		1152, 2140, 270, 0, 0,         // 1 the second mouth
		700, 1460, 35, 0, 0,           // 2 the machine hall from inside
		1730, 1940, 315, 4, 0,         // 3 the post
		-96, 560, 270, -10, 0,         // 4 the vestibule's steps: D9, H
		-96, -300, 270, 0, 0,          // 5 H
		500, -912, 0, 0, 0,            // 6 G
		1200, -1700, 270, -25, 0,      // 7 F under the sky
		1200, -3400, 270, -25, 0,      // 8 E under the sky
		600, -4272, 180, -25, 0,       // 9 D under the sky
		-700, -4272, 180, -25, 0,      // 10 C under the sky
		-1200, -5000, 270, 0, 0,       // 11 B
		-1200, -6760, 270, 0, 0,       // 12 the hall from D1: BLUE leaning, the breach
		-1200, -7250, 270, 10, 0,      // 13 the breach
		200, -4000, 180, 10, 0,        // 14 W3's heap
		500, -1056, 180, 10, 0,        // 15 the north stair's heap
		1700, -4120, 0, 10, 0,         // 16 E3's heap
		1700, -1944, 0, 10, 0,         // 17 E4's heap
		300, 2144, 0, 0, 0,            // 18 the night room (the brass frame covered)
		128, 900, 90, 0, 0,            // 19 the source's spot
		// the board's own
		1152, 1468, 90, -8, 0,         // 20 the dead machine from the front
		-1552, -7300, 270, 0, 0,       // 21 the hall's frame 161, close
		-1700, -7056, 180, 0, 0,       // 22 the hall's frame 162, close
		-130, -368, 0, 0, 0,           // 23 RED's far side 261 in H
		-1200, -6872, 90, 0, 0,        // 24 D1 from the hall: its leaf, its notice, A's letter plate beyond
		-1160, -5900, 200, 0, 0,       // 25 FW1's direction plate in A
		-1000, -4940, 45, 0, 0,        // 26 E2, the room
		1320, -3660, 30, 0, 0,         // 27 W4, the room
		-2070, -6370, 45, 0, 0,        // 28 W1, the room
		-1200, -6600, 90, 0, 0,        // 29 A, its length
		352, 1740, 90, 0, 0,           // 30 the passage: the yellow door, DN beyond
		-1160, -5648, 180, 0, 0,       // 31 A's window onto the yard
		552, -4100, 90, -10, 0,        // 32 the court
		1200, -4060, 270, 0, 1,        // 33 D5 shut THEN: a Doom door AFTER
		420, 2144, 0, 0, 2             // 34 the brass frame AFTER, close (DN shut THEN)
	};
	int boardState;
	void BoardView(Actor mo, int j)
	{
		int n = BVIEWS.Size() / 5;
		if (j >= 2 * n)
		{
			if (j == 2 * n) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST board over: %d views", n); Done(); }
			return;
		}
		bool after = j < n;
		int v = after ? j : j - n;
		int st = after ? int(BVIEWS[v * 5 + 4]) : 0;
		if (j == 0)
		{
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			TourState(0, 0);
			boardState = 0;
		}
		if (j == n) { TourState(2, 0); boardState = 0; }
		if (after && st != boardState)
		{
			if (boardState) TourState(0, 0);
			if (st == 1) { Door(65, 0); th.Snap(Cause(65)); Settle(); }
			if (st == 2) { Door(88, 0); th.Snap(Cause(88)); Settle(); }
			boardState = st;
		}
		Console.MidPrint(smallfont, "");
		double x = BVIEWS[v * 5] + (after ? AX : 0), y = BVIEWS[v * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = BVIEWS[v * 5 + 2];
		tourCam.pitch = BVIEWS[v * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST board view=%d %s %d (%d,%d) %d", j, after ? "after" : "now", v,
			int(x), int(y), int(BVIEWS[v * 5 + 2]));
	}
	void BoardViews(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 3) RunMachine(mo);
		if (tic == 18) Console.MidPrint(smallfont, "");
		if (tic < 20 || (tic - 20) % 70) return;
		BoardView(mo, (tic - 20) / 70);
	}
}
