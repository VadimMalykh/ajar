// MAP25's AFTER, its looks (PLAN.md, "Look: MAP25's AFTER, the board (2026-12-03; chosen 2026-12-04: sky 1, the base
// alone in every group)"; tools/look25_after.py places these, tools/gfx_look25_after.py draws their sprites). Only a
// build with AFTER's look (AJAR_AFTER25 not 0, or a group of the table MIX_AFTER not 0: as chosen, every group) places
// any; a map without them is as it was.
//   args[1] 0  a picture that survives AFTER on its wall: a wall sprite (its angle away from the wall), its top at
//              its height over the floor; args[0] the picture's number: sprite AJ0P, AJ0Q ... by args[0] / 26, frame args[0] % 26.
//              Not solid, not shot, no tid, counted for nothing
//   args[1] 1  a marker: the colour door args[0] (BLUE) wears its eighty-year look (DoorSprite's table) wherever it is
//              (AjarDoor.Show). Look only: it is the colour door it was (IsOld false: taken and hung as any)
//   args[1] 2  a marker: the frame whose line id is args[0] shows AJ0FRAME, not AJFRAME, while empty (AjarHandler.Link).
//              Only the empty face: any other blank (an old self AFTER, then.zs OldHangAfter's AJDQn or AJDEn, drawn
//              on the frame's line) passes through as it is, so an old self is seen in an aged frame. On a far side
//              AFTER (261, 262, 263: since 2026-12-05, PLAN.md "MAP25: the yellow door NOW, the cloakroom's backpack,
//              AFTER one storey and its frames old") the same marker ages its shut face: the colour door's own AJDRn
//              (its door hangs nowhere) shows as AJDEn, gfx_olddoor's eighty-year leaf, the old self's face
class AjarDecorAfter25 : Actor
{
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
	Sprites:           // only so that these sprites are loaded (AJE1..6: DoorSprite's)
		AJ0Q A -1;
		AJ0R A -1;
		AJ0S A -1;
		AJE1 A -1;
		AJE2 A -1;
		AJE3 A -1;
		AJE4 A -1;
		AJE5 A -1;
		AJE6 A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJ0P', 'AJ0Q', 'AJ0R', 'AJ0S' };     // (look25_after.PIC_SPRITES)
		if (args[1] != 0) { bInvisible = true; return; }
		sprite = GetSpriteIndex(sprs[clamp(args[0] / 26, 0, sprs.Size() - 1)]);
		frame = args[0] % 26;
	}

	// AjarDoor.Show: the sprite colour door c wears by a marker, or -1
	static int DoorSprite(int c)
	{
		// the eighty-year leaves, RED to PINK: tools/gfx_olddoor.py's AJE1..AJE6 (frame A, as AJQ's and AJD's; drawn
		// by the task map25-machine-after for an old self AFTER, which the engine draws on its line instead)
		static const name aged[] = { 'AJE1', 'AJE1', 'AJE2', 'AJE3', 'AJE4', 'AJE5', 'AJE6' };
		let it = ThinkerIterator.Create("AjarDecorAfter25");
		AjarDecorAfter25 d;
		while (d = AjarDecorAfter25(it.Next()))
			if (d.args[1] == 1 && d.args[0] == c && c >= 1 && c <= 6) return GetSpriteIndex(aged[c]);
		return -1;
	}

	// AjarHandler.Link: the blank texture of an empty line `id` (a frame's AJFRAME AFTER aged; a far side's shut face
	// AJDRn AFTER aged, AJDEn; an old self's face as given)
	static string Blank(int id, string tex)
	{
		string aged = "";
		if (tex ~== "AJFRAME") aged = "AJ0FRAME";
		else if (tex.Length() == 5 && tex.Left(4) ~== "AJDR" && tex.ByteAt(4) >= 0x31 && tex.ByteAt(4) <= 0x36)
			aged = "AJDE" .. tex.Mid(4, 1);
		if (aged == "") return tex;
		let it = ThinkerIterator.Create("AjarDecorAfter25");
		AjarDecorAfter25 d;
		while (d = AjarDecorAfter25(it.Next()))
			if (d.args[1] == 2 && d.args[0] == id) return aged;
		return tex;
	}
}

// === MAP25's AFTER look board (MODE=30; tools/board25a_shots.sh, tools/smoke_MAP25_30.cfg, _30b.cfg) ==================
// Every view AFTER (THEN open, the machine running: as the tour's AfterViews), then every view's NOW twin (the same
// camera at NOW's x, every region taken), then the THEN twin (THEN's x, THEN open) of each view marked 8 (the
// arrival's: the player comes into AFTER from THEN, through the clocked door in the machine's frame). A view every 70
// tics from tic 20; each prints its pass and number (the shot script files the screenshots by those lines). BVIEWS:
// (x NOW, y, angle, pitch, state): state & 3: 0 as the tour's, 1 D5 shut THEN (a Doom door AFTER), 2 DN shut THEN
// (the brass frame AFTER uncovered), 3 RED hung NOW in 101 (its old self AFTER in 161, forty years: then.zs
// OldHangAfter; RED back where it leaned when the view is past); + 8: shot THEN too. tools/board25a_views.py names them and gives each its group
// (keep the two in step).
extend class OpenDoorTest
{
	static const double BVIEWS[] = {
		700, 1460, 35, 0, 8,           // 0 the machine hall from inside
		1730, 1940, 315, 4, 8,         // 1 the post
		-96, 560, 270, -10, 8,         // 2 the vestibule's steps: D9, H
		-96, -300, 270, 0, 0,          // 3 H
		500, -912, 0, 0, 0,            // 4 G
		1200, -1700, 270, -25, 0,      // 5 F under the sky
		1200, -3400, 270, -25, 0,      // 6 E under the sky
		600, -4272, 180, -25, 0,       // 7 D under the sky
		-700, -4272, 180, -25, 0,      // 8 C under the sky
		-1200, -5000, 270, 0, 0,       // 9 B
		-1200, -6760, 270, 0, 0,       // 10 the hall from D1: BLUE leaning, the breach
		-1200, -7250, 270, 10, 0,      // 11 the breach
		200, -4000, 180, 10, 0,        // 12 W3's heap
		500, -1056, 180, 10, 0,        // 13 the north stair's heap
		1700, -4120, 0, 10, 0,         // 14 E3's heap
		1700, -1944, 0, 10, 0,         // 15 E4's heap
		300, 2144, 0, 0, 8,            // 16 the night room (the brass frame covered)
		128, 900, 90, 0, 8,            // 17 the source's spot
		1152, 1700, 270, 0, 8,         // 18 out of the machine's south frame: the hall (the arrival AFTER)
		1152, 1428, 90, -8, 8,         // 19 the machine's south face from 300 away
		-1420, -7250, 235, 0, 0,       // 20 the hall's frame 161, close (BLUE leaning before it)
		-1700, -7056, 180, 0, 0,       // 21 the hall's frame 162, close
		-130, -368, 0, 0, 0,           // 22 RED's far side 261 in H
		-1200, -6872, 90, 0, 0,        // 23 D1 from the hall: its leaf, its notice, A's letter plate beyond
		-1150, -6080, 180, 0, 0,       // 24 FW1's mouth in A: its notice and its direction plate
		-1000, -4940, 45, 0, 0,        // 25 E2, the room
		1320, -3660, 30, 0, 0,         // 26 W4, the room
		-2070, -6370, 45, 0, 0,        // 27 W1, the room
		-1200, -6600, 90, 0, 0,        // 28 A, its length
		352, 1740, 90, 0, 8,           // 29 the passage: the yellow door, DN beyond
		-1160, -5648, 180, 0, 0,       // 30 A's window onto the yard
		552, -4100, 90, -10, 0,        // 31 the court
		1200, -4060, 270, 0, 1,        // 32 D5 shut THEN: a Doom door AFTER
		420, 2144, 0, 0, 10,           // 33 the brass frame AFTER, close (DN shut THEN)
		-1420, -7250, 235, 0, 3        // 34 the hall's frame 161 with an old self in it (RED hung NOW in 101): view 20's camera
	};
	int boardState;
	Vector3 redWas; double redAngle;
	static const string BPASS[] = { "after", "now", "then" };
	// slot j: (pass 0 AFTER, 1 NOW, 2 THEN; view), or pass -1 past the end
	int, int BoardSlot(int j)
	{
		int n = BVIEWS.Size() / 5;
		if (j < n) return 0, j;
		if (j < 2 * n) return 1, j - n;
		int k = j - 2 * n;
		for (int v = 0; v < n; v++)
			if (int(BVIEWS[v * 5 + 4]) & 8) { if (k == 0) return 2, v; k--; }
		return -1, 0;
	}
	void BoardView(Actor mo, int j)
	{
		int pass, v;
		[pass, v] = BoardSlot(j);
		if (pass < 0)
		{
			int prev; int pv;
			[prev, pv] = BoardSlot(j - 1);
			if (prev >= 0) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST board over: %d slots", j); Done(); }
			return;
		}
		int st = pass == 0 ? int(BVIEWS[v * 5 + 4]) & 3 : 0;
		if (j == 0)
		{
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			TourState(0, 0);
			boardState = 0;
		}
		int fp; int fv;
		[fp, fv] = BoardSlot(j - 1);
		if (j > 0 && fp != pass) { if (boardState == 3) BoardRedBack(mo); TourState(pass == 1 ? 2 : 0, 0); boardState = 0; }
		if (pass == 0 && st != boardState)
		{
			if (boardState == 3) BoardRedBack(mo);
			if (boardState) TourState(0, 0);
			if (st == 1) { Door(65, 0); th.Snap(Cause(65)); Settle(); }
			if (st == 2) { Door(88, 0); th.Snap(Cause(88)); Settle(); }
			if (st == 3 && !red.frame)
			{
				if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
				redWas = red.pos; redAngle = red.angle;
				red.Used(mo);
				h.UseFrame(F(101), mo);
				Settle();
			}
			boardState = st;
		}
		Console.MidPrint(smallfont, "");
		double x = BVIEWS[v * 5] + (pass == 0 ? AX : pass == 2 ? OFF : 0), y = BVIEWS[v * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = BVIEWS[v * 5 + 2];
		tourCam.pitch = BVIEWS[v * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST board view=%d %s %d (%d,%d) %d", j, BPASS[pass], v,
			int(x), int(y), int(BVIEWS[v * 5 + 2]));
	}
	// (state 3 past) RED down from 101 and back where it leaned
	void BoardRedBack(Actor mo)
	{
		if (red.frame == F(101)) h.UseFrame(F(101), mo);
		if (h.carried == red) { h.DropDoor(red, mo); h.carried = null; red.SetOrigin(redWas, false); red.angle = redAngle; }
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
