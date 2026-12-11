// The building site (MAP29; the fitter's lab, map FITTER: tools/map_fitter.py, ajarmap.site; PLAN.md, "The fitter's
// lab: the building site, a blank becomes a Stray door"). The tests: fittertest.zs, MODE 7 and up.
//
//   S1  A SITE FRAME (ajarmap.site): an AjarFrame with args[4] SITE (19), a plain door frame set in a wall with no room
//       behind it: the ground goes on behind its line. While nothing hangs there its line is open (Bare): no wall, no
//       picture, nothing blocks, and the ground behind is seen through it.
//   S2  An UNCUT BLANK hung there is cut onto nothing: it is a Stray door from then on (args[1] STRAY, the game's own:
//       its look, its label, its back), hung in the frame by AjarHandler.Hang as any Stray door, so that it opens at
//       once onto a place drawn from the level's pool, stays open, shuts and is gone with whatever stands in its opening
//       (StrayTick, StrayShut). It stays open STRAY_TICS (5 seconds, the longest), not a drawn time: it is made once.
//       Said: MADE, the Stray door's own line after it, as one message. Any blank does this, not only BLANK IV.
//       With the pool empty just then (its places in use), refused as a Stray door is with nowhere to open, and the
//       blank stays uncut in the hand.
//   S3  ANY OTHER DOOR is refused there: NO_ROOM (a cut door hung on nothing is not designed). Empty hands: EMPTY.
//       With the made Stray door open in it, the frame is as any frame a Stray door hangs in (UseFrame).
//   S4  A LEVEL'S POOL OF ITS STRAY PLACES ALONE: an AjarStrayPlacesOnly thing in the map (ajarmap.places_only,
//       editor number 20562): StrayPool takes the level's stray places (lines 270..289) and not the far side of any
//       door that hangs nowhere (PlacesOnly).
// The hooks in ajar.zs (one line each): AjarHandler.UseFrame (Uses, first of all), StrayPool (PlacesOnly), Link (Bare).

class AjarStrayPlacesOnly : Actor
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

class AjarSite play
{
	const SITE = 19;           // AjarFrame args[4] (ajarmap.SITE)
	const NO_ROOM = "There is no room behind this frame.";
	const EMPTY = "A door frame, and no room behind it.";

	clearscope static bool IsSite(AjarFrame f) { return f && f.args[4] == SITE; }

	static string Made(string was)
	{
		return String.Format("The %s door is cut where no room was built.\nIt belongs nowhere: it is a STRAY door now.\n", was)
			.. "The STRAY door opens onto somewhere. It will not stay.";
	}

	// S4 (AjarHandler.StrayPool)
	static bool PlacesOnly()
	{
		let it = ThinkerIterator.Create("AjarStrayPlacesOnly");
		return it.Next() != null;
	}

	// S1 (AjarHandler.Link, a line given no target): a site frame's line is open ground, not a wall
	static void Bare(AjarHandler h, int id, Line l)
	{
		if (!IsSite(h.FindFrame(id))) return;
		l.flags &= ~(Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK);
		TextureID none;
		none.SetNull();
		l.sidedef[0].SetTexture(Side.mid, none);
	}

	// AjarHandler.UseFrame, first of all: S2 and S3 at a site frame. True: done here.
	static bool Uses(AjarHandler h, AjarFrame f, Actor user)
	{
		if (!IsSite(f) || f.door) return false;         // (the made Stray door open in it: as any frame)
		AjarDoor d = h.carried;
		if (!d) { h.Say(EMPTY); return true; }
		if (!AjarBlank.Uncut(d)) { h.Say(NO_ROOM); return true; }
		if (!h.StrayRoom()) { h.Say(String.Format("The %s door has nowhere to open onto here.", d.Label())); return true; }
		string was = d.Label();
		d.args[1] = AjarDoor.STRAY;                     // S2: the game's Stray door from now on
		d.args[0] = 0;
		h.Hang(d, f);                                   // draws its place, links both ways, stands its leaf open
		d.strayTics = AjarHandler.STRAY_TICS;           // made once: the longest time, not a drawn one
		h.carried = null;
		h.PlaySet(user);
		h.Say(Made(was));
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info site: %s made a STRAY door at %d, open onto %d for %d tics (t=%d)",
			was, f.args[0], d.args[0], d.strayTics, level.maptime);
		return true;
	}
}
