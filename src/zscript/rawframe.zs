// BEFORE's frames are builders' doorways (PLAN.md, "BEFORE's frames are builders' doorways, the pattern plate, the
// maker's plate", 2026-12-20): a frame that stands BEFORE (MAP24's piers, MAP30's town) is new unpainted timber
// (tools/gfx_rawframe.py: AJRAWTR, AJRAWTF, its empty face AJRAWFR), built by tools/ajarmap.recess(**RAW_FRAME),
// which writes the empty face on the portal line's sides as the UDMF field user_blank. The frame and its rule are as
// any frame's: only the picture of the empty frame differs.
// A far side can have a shut face of its own too (ajarmap.RAW_FAR, the UDMF field user_shut): MAP24's trial pit, 242,
// is a doorway boarded up (AJRAWBD) until BLUE hangs BEFORE, not BLUE's blue face (2026-12-22).
// The hook in ajar.zs (one line): AjarHandler.Link, the blank of a line given no target.
class AjarRawFrame play
{
	// The face of the line l given no target: a far side's own shut face (user_shut), whatever door it is of; a
	// frame's own empty face (user_blank) where the frame's would be AJFRAME
	clearscope static string Blank(Line l, string tex)
	{
		if (!l) return tex;
		string own = l.sidedef[0].GetUDMFString('user_shut');
		if (own != "") return own;
		if (!(tex ~== AjarHandler.FRAME_TEX)) return tex;
		own = l.sidedef[0].GetUDMFString('user_blank');
		return own == "" ? tex : own;
	}
}
