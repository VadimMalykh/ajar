// The jigsaw wall lab's lock (map JIGSAW, tools/map_jigsaw.py; PLAN.md, "The jigsaw wall lab"). Frames 101..106 stand
// in a row in the hall, west to east; the six far sides stand in the same order in the yard: far side k is the door
// of colour k's (RED 1, BLUE 2, GREEN 3, YELLOW 4, VIOLET 5, PINK 6). The row is "in order" when frame 100 + k holds
// door k for every k: then the six openings are one window onto the yard.
//
// Each tic the lock reads what hangs in the six frames: how many doors are in their own place, and the longest run
// of neighbouring frames whose doors are neighbours in the same order (frames k, k+1, .. holding doors j, j+1, ..:
// that stretch of the window is one piece of the picture, if moved sideways). When the six are in order the steel
// shutter in the hall's south wall (tag 960) opens; when they no longer are it shuts. Each change is said on the
// screen: "The wall: 3 of 6 in place, the longest run in order 3." Plain ZScript on this map only (named in its
// MAPINFO); nothing in ajar.zs.

class JigsawLock : EventHandler
{
	const FRAME = 100;          // frame k's line id: FRAME + k (map_jigsaw.FRAME)
	const SHUT_TAG = 960;       // the shutter (map_jigsaw.SHUT_TAG)
	int inPlace, longest;       // as last read
	int doors;                  // how many of the six frames hold a door
	bool whole;                 // all six in order: the shutter is (going) up
	int at[7];                  // the colour of the door in frame k (0: none), 1..6; -1: a door of no colour
	int changes;                // how many times the reading changed (the tests count)
	int opens, shuts;           // how many times the shutter was sent up, and down
	string said;                // the last thing said
	bool quiet;                 // the tests turn the screen messages off where they hang many orders in a row

	static JigsawLock Get() { return JigsawLock(EventHandler.Find("JigsawLock")); }

	// The longest run of frames k..k+n-1, each holding a door, with door(k + i) = door(k) + i.
	static int RunOf(int a1, int a2, int a3, int a4, int a5, int a6)
	{
		Array<int> c;
		c.Push(a1); c.Push(a2); c.Push(a3); c.Push(a4); c.Push(a5); c.Push(a6);
		int best = 0, run = 0;
		for (int k = 0; k < 6; k++)
		{
			if (!c[k]) run = 0;
			else if (k > 0 && c[k - 1] && c[k] == c[k - 1] + 1) run++;
			else run = 1;
			best = max(best, run);
		}
		return best;
	}

	// What frame f holds: 0 no door, its door's colour, or -1 for a door of no colour (an unpainted blank, the hatch
	// door): a door in no place of its own, that neighbours no other.
	static int Holds(AjarFrame f)
	{
		if (!f || !f.door || f.door.frame != f) return 0;
		int c = f.door.Colour();
		return c ? c : -1;
	}

	void Read()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		int n = 0, d = 0;
		Array<int> c;
		c.Push(0);
		for (int k = 1; k <= 6; k++)
		{
			c.Push(Holds(h.FindFrame(FRAME + k)));
			if (c[k]) d++;
			if (c[k] == k) n++;
		}
		int l = RunOf(c[1], c[2], c[3], c[4], c[5], c[6]);
		bool changed = false;
		for (int k = 1; k <= 6; k++) if (c[k] != at[k]) { at[k] = c[k]; changed = true; }
		inPlace = n;
		longest = l;
		doors = d;
		if (!changed) return;
		changes++;
		bool now = n == 6;
		if (now && !whole) { level.ExecuteSpecial(11 /* Door_Open */, null, null, false, SHUT_TAG, 32); opens++; }
		if (!now && whole) { level.ExecuteSpecial(10 /* Door_Close */, null, null, false, SHUT_TAG, 32); shuts++; }
		whole = now;
		if (!d) said = "";
		else if (now) said = "The wall is whole: all six in order.\nThe shutter opens.";
		else said = String.Format("The wall: %d of 6 in place,\nthe longest run in order %d.", n, l);
		if (said != "" && !quiet) Console.MidPrint(null, said);
	}

	override void WorldTick()
	{
		if (!(level.mapname ~== "JIGSAW")) return;
		Read();
	}
}
