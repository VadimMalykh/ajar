// MAP34's look board (task map34-look; PLAN.md, "Look: MAP34 (started 2026-12-27)"): its four groups (tools/look34.py:
// spec, rig, end, joins) from the spots a player stands at, eye height. MAP=MAP34 MODE=2 tools/smoke.sh
// (tools/smoke_MAP34_2.cfg shoots at 70 n); tools/board34_shots.sh makes the board's pictures of it. A view's name begins
// with its group; nothing is checked. Only the engine's and the level's common classes, so that it runs on another build's
// package too (this file, its include and its mapinfo word put in: tools/board34_make.py does it).
// The rooms' own coordinates (their generators') by the corner of each: SX.., RX.., EX..; THEN y + 8192.
// He carries every weapon at the start, so that the hatch's shelves and the rack are full. The monsters stay (the cell and
// the cages are views), blind to him. For the bones the valve is thrown to starved for two views and back.

class Map34LookTest : EventHandler
{
	const T = 8192;
	const SX = 192;  const SY = 3696;
	const RX = 1536; const RY = 4384;
	const EX = 4224; const EY = 5056;
	int tic, cur, viewN;
	bool finished;
	Actor fig;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 2 && level.mapname ~== "MAP34"; }
	bool Seg(int n) { bool now = tic >= cur && tic < cur + n; cur += n; return now; }
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	override void PlayerEntered(PlayerEvent e)
	{
		if (!Testing()) return;
		let mo = players[e.PlayerNumber].mo;
		static const string all[] = { "Chainsaw", "Shotgun", "SuperShotgun", "Chaingun", "RocketLauncher", "PlasmaRifle", "BFG9000" };
		for (int i = 0; i < all.Size(); i++) mo.GiveInventory(all[i], 1);
	}

	// a view of 70 tics, shot about 50 into it; `cause` (0: none) set to `setting` at its beginning
	void V(Actor mo, string what, double x, double y, double ang, double pitch = 0, int cause = 0, int setting = 0)
	{
		if (Seg(1))
		{
			Put(mo, x, y, ang, pitch);
			Info(String.Format("view %d @%d: %s", viewN++, tic, what));
		}
		if (Seg(1) && cause)
		{
			let tn = AjarThenHandler.Get();
			let c = tn.FindCause(cause);
			if (c) tn.SetCause(c, setting, null);
			// (the creature's keeper follows the cause only in a go: out of one it is told)
			let it = ThinkerIterator.Create("AjarSpecCell");
			let k = AjarSpecCell(it.Next());
			if (k && k.ready && k.starved != (setting == 1)) { if (setting == 1) k.Starve(); else k.Feed(true); }
		}
		if (Seg(68)) Put(mo, x, y, ang, pitch);
	}
	void Put(Actor mo, double x, double y, double ang, double pitch)
	{
		double z = level.PointInSector((x, y)).floorplane.ZatPoint((x, y));
		if (mo.pos != (x, y, z)) mo.SetOrigin((x, y, z), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			mo.bInvisible = true;
			// a later self's figure on P4's mark THEN, as crew.zs puts it there in the go
			fig = Actor.Spawn("AjarFigure", (RX + 384, RY + 800 + T, level.PointInSector((RX + 384, RY + 800 + T)).floorplane.ZatPoint((RX + 384, RY + 800 + T))));
			if (fig) { fig.angle = 0; fig.A_SetTranslation('AjarLater'); }
			let sh = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
			if (sh && fig) sh.SelfShow(fig, fig.sprite, fig.frame);      // (without the rifle: goes.zs)
		}
		Console.MidPrint(smallfont, "");             // (no message over the pictures)
		cur = 2;
		Seg(16);
		V(mo, "joins: the hatch from the room's middle", 256, 400, 270);
		V(mo, "joins: the hatch close, what he carried", 256, 84, 270, 3);
		V(mo, "joins: the hatch from the side", 90, 70, 318, 3);
		V(mo, "spec: H from its way in, toward the first bait's place", SX + 48, SY + 40, 36);
		V(mo, "spec: H from its way in, up its west side", SX + 48, SY + 40, 74);
		V(mo, "spec: the first bait's place", SX + 470, SY + 280, 42, 6);
		V(mo, "spec: the cell from H, the creature in it", SX + 384, SY + 560, 90);
		V(mo, "spec: the keeper's corner in H", SX + 330, SY + 250, 300, 8);
		V(mo, "spec: the bones NOW from H", SX + 384, SY + 800, 90, 12, 41, 1);
		V(mo, "spec: the bones NOW from F's side", SX + 352, SY + 1080, 285, 22);
		V(mo, "spec: F from the cell's mouth, the second bait's place", SX + 384, SY + 1020, 90, 0, 41, 0);
		V(mo, "spec: F's west side", SX + 540, SY + 1130, 140, 2);
		V(mo, "spec: K NOW, the valve and the pipe", SX + 830, SY + 392, 306, -4);
		V(mo, "spec: K NOW, the valve close", SX + 976, SY + 222, 270, 4);
		V(mo, "spec: K THEN from the doorway, the tank", SX + 1016, SY + 352 + T, 208, 0);
		V(mo, "spec: K THEN from across the room, the tank", SX + 804, SY + 180 + T, 46, -2);
		V(mo, "spec: K THEN, the valve and the pipe to the tank", SX + 830, SY + 392 + T, 306, -4);
		V(mo, "spec: K THEN, the valve close", SX + 976, SY + 222 + T, 270, 4);
		V(mo, "rig: from N's START lever toward the far board", RX + 44, RY + 1440, 350, -3);
		V(mo, "rig: post STAIR, its lever, sign and mark", RX + 270, RY + 1034, 158, -4);
		V(mo, "rig: over the pit from N", RX + 256, RY + 960, 280, 2);
		V(mo, "rig: from F back to N", RX + 1136, RY + 1184, 184, -3);
		V(mo, "rig: the far board from F", RX + 960, RY + 1190, 0, -10);
		V(mo, "rig: the north gallery, post BRIDGE 2 at its end", RX + 700, RY + 1540, 0);
		V(mo, "rig: post BRIDGE 2 close", RX + 1250, RY + 1536, 0, 8);
		V(mo, "rig: the booth from its way in, post SHUTTER", RX + 936, RY + 880, 262, -5);
		V(mo, "rig: the booth from M over the gap", RX + 420, RY + 560, 14);
		V(mo, "rig: post BRIDGE 1 on the south gallery", RX + 110, RY + 100, 344, -4);
		V(mo, "rig: post BOOTH DOOR at the east gallery's end", RX + 1340, RY + 460, 90, -4);
		V(mo, "rig: post SPAN with a figure on it, through the clocked doorway", RX + 106, RY + 1496, 112);
		V(mo, "rig: post SPAN from the south gallery's doorway", RX + 106, RY + 104, 248);
		V(mo, "rig: the hall THEN from the cross-walk", RX + 64, RY + 1200 + T, 316, 2);
		V(mo, "rig: post SPAN THEN close", RX + 190, RY + 800 + T, 0, 4);
		V(mo, "end: the hall from the drop", EX + 48, EY + 60, 28);
		V(mo, "end: its sign of slowness", EX + 120, EY + 190, 32, -3);
		V(mo, "end: the east wall, latch A, the glass, RED's frame", EX + 900, EY + 250, 0);
		V(mo, "end: the Cyberdemon's cage", EX + 260, EY + 250, 180);
		V(mo, "end: the Revenant's cage", EX + 640, EY + 260, 90);
		V(mo, "end: the sealed room through the glass", EX + 1200, EY + 384, 0, 2);
		V(mo, "end: the way out and its lamps", EX + 1000, EY + 240, 298);
		V(mo, "end: the passage's last leg, latch B", EX + 1376, EY + 600, 90);
		V(mo, "joins: the passage behind W2", 640, 5408, 0);
		V(mo, "joins: behind the rig, south", 3088, 5380, 270);
		V(mo, "joins: ... and east", 3130, 4864, 0);
		V(mo, "joins: the end's start room", EX - 180, EY - 200, 24);
		V(mo, "joins: the way out from behind D, the rack", EX + 1100, EY - 50, 284);
		V(mo, "joins: the rack close", EX + 1076, EY - 208, 0, 2);
		V(mo, "joins: the exit door", EX + 1120, EY - 190, 270);
		Seg(4);
		if (Seg(1)) { Info("views done"); finished = true; }
	}
}
