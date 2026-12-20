// BEFORE's frames are builders' doorways (PLAN.md, "BEFORE's frames are builders' doorways, the pattern plate, the
// maker's plate", 2026-12-20): a frame that stands BEFORE (MAP24's piers, MAP30's town) is new unpainted timber
// (tools/gfx_rawframe.py: AJRAWTR, AJRAWTF, its empty face AJRAWFR), built by tools/ajarmap.recess(**RAW_FRAME),
// which writes the empty face on the portal line's sides as the UDMF field user_blank. The frame and its rule are as
// any frame's: only the picture of the empty frame differs.
// The hook in ajar.zs (one line): AjarHandler.Link, the blank of a line given no target.
class AjarRawFrame play
{
	// The empty face of the frame line l: its own (user_blank) where the frame's would be AJFRAME
	clearscope static string Blank(Line l, string tex)
	{
		if (!l || !(tex ~== AjarHandler.FRAME_TEX)) return tex;
		string own = l.sidedef[0].GetUDMFString('user_blank');
		return own == "" ? tex : own;
	}
}
