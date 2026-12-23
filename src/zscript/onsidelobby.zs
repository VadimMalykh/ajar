// The lobby on its side (MAP22's THEN: tools/onside_lobby.py, tools/side22.py; PLAN.md, "The lobby on its side: the
// design agreed, and the lab"). The two frames' moves are the side lab's (onside.zs S5..S7: two AjarSideTurn things).
// Here: what stands and lies in the lobby U is seen in the turned lobby T.
//   Twins  Every monster, alive or dead, inside U (the lobby and the gallery), and every fixed thing that stands in the
//          places the copies are made of (lamps, candelabras, the candle), is seen in T at its turned place as a picture
//          twin: the thing's own picture drawn on its wall as the side lab's imp was (a card about its own up
//          axis, turned toward the eye, leaning near its axis), following its place, frame, facing and death each tic.
//          A twin is not solid, cannot be shot and hurts nobody; a fixed thing that is solid in U has unseen blocks in T
//          where its body lies (AjarSideTwinBlock).
//   Pairs  Every pick-up lying inside U (also one dropped or spawned after the map began) has a twin in T, the same
//          thing at its turned place, drawn lying (rolled a quarter), taken where it can be
//          touched; taken in either place, it is gone from both (onside.zs SyncShelf, made general).
//          A key's twin has no pick-up flag, or the automap would show it (TouchKeys).
//   Sill   A's move caps his speed out of T's wall (AjarSideTurn.user_vcap, onside.zs CapOut): he steps out of the
//          standing frame onto the ledge, not thrown over it. Where he comes down on the frame's sill (the slant and
//          side-step entries: little speed left) and stands there without walking, he is carried on out over the sill
//          at SILL_PUSH a tic (as if it leant out), so that every entry ends at rest on the ledge; walking he goes his
//          own way (the way back in through A is walked).
//   Quiet  While he is in T no monster of U keeps him as its target (it cannot see him there: T is joined to nothing
//          of U).
// What is seen through the frames (the pits, copy B, the copy behind A in T) is the room as built: no things there.

// The lobby's numbers (onside_lobby.py LOBBY_T): U's box, the scenery's boxes, T's turn (U's (x, y, z) is T's
// (x + dx, oy + k z, (y0 - y) / k)) and T's footprint.
class AjarSideLobby : Actor
{
	double user_ux1, user_uy1, user_ux2, user_uy2;
	double user_s1x1, user_s1y1, user_s1x2, user_s1y2, user_s2x1, user_s2y1, user_s2x2, user_s2y2;
	double user_s3x1, user_s3y1, user_s3x2, user_s3y2, user_s4x1, user_s4y1, user_s4x2, user_s4y2;
	double user_dx, user_oy, user_y0, user_k;
	double user_tx1, user_ty1, user_tx2, user_ty2;
	double user_gz, user_facey;
	int user_piece;                 // (not 0) only what stands in sectors of this piece of a joined level (their user_piece)
	int user_yaw;                   // 90: T's floor is U's EAST wall (MAP26's hall): U is first turned a quarter about the
	                                // vertical, (x, y) -> (-y, x), as AjarSideTurn.L does (onside.zs)
	Default
	{
		Radius 1;
		Height 1;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
	double K() { return user_k > 0 ? user_k : 1.0; }
	Vector3 Turned(Vector3 p)
	{
		if (user_yaw == 90) p = (-p.y, p.x, p.z);
		return (p.x + user_dx, user_oy + K() * p.z, (user_y0 - p.y) / K());
	}
	Vector3 Back(Vector3 q)
	{
		Vector3 p = (q.x - user_dx, user_y0 - K() * q.z, (q.y - user_oy) / K());
		return user_yaw == 90 ? (p.y, -p.x, p.z) : p;
	}
	bool InU(Vector3 p)
	{
		return p.x > user_ux1 && p.x < user_ux2 && p.y > user_uy1 && p.y < user_uy2
			&& (!user_piece || level.PointInSector(p.xy).GetUDMFInt('user_piece') == user_piece);
	}
	static bool InBox(Vector3 p, double x1, double y1, double x2, double y2)
	{
		return x2 > x1 && p.x > x1 && p.x < x2 && p.y > y1 && p.y < y2;
	}
	bool InScenery(Vector3 p)
	{
		return InBox(p, user_s1x1, user_s1y1, user_s1x2, user_s1y2) || InBox(p, user_s2x1, user_s2y1, user_s2x2, user_s2y2)
			|| InBox(p, user_s3x1, user_s3y1, user_s3x2, user_s3y2) || InBox(p, user_s4x1, user_s4y1, user_s4x2, user_s4y2);
	}
	bool InT(Vector3 p) { return p.x > user_tx1 && p.x < user_tx2 && p.y > user_ty1 && p.y < user_ty2; }
}

// A thing of U drawn at its turned place in T (a card: the picture its source shows this tic).
class AjarSideTwin : Actor
{
	Actor src;
	AjarSideLobby lobby;
	bool fixed;                     // a fixed thing (its twin made once; blocks where it is solid)
	double wa;                      // its source's facing, an angle in U
	Vector3 feet;                   // the card's pivot this tic (the tests)
	double bearing, leanDir, leanTo, lean, eyeAxis;
	Vector3 upDir;
	bool posed;
	const LEAN_MIN = 30;            // (the side lab's imp's)
	const LEAN_MAX = 30;
	const LEAN_STEP = 30;
	const LEAN_HOLD = 2;
	Default
	{
		Radius 1;
		Height 1;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +FLATSPRITE +SPRITEANGLE +NOTONAUTOMAP
	}
	States
	{
	Spawn:
		TROO A -1;
		Stop;
	}
	// it follows its source in its own tic: made after its source, it ticks after it (the source's place, frame and
	// facing of this tic, not the last one's); AjarSideLobbyHandler makes and ends twins
	override void Tick() { if (src && lobby) Follow(); }

	static AjarSideTwin Make(AjarSideLobby l, Actor a, bool fixed)
	{
		let tw = AjarSideTwin(Actor.Spawn("AjarSideTwin", l.Turned(a.pos)));
		if (!tw) return null;
		tw.src = a;
		tw.lobby = l;
		tw.fixed = fixed;
		tw.Follow();
		tw.ClearInterpolation();
		return tw;
	}
	double K() { return lobby ? lobby.K() : 1.0; }

	// the source's picture, place and facing this tic
	void Follow()
	{
		if (!src) return;
		sprite = src.sprite;
		frame = src.frame;
		bBright = src.CurState && src.CurState.bFullbright;
		bInvisible = src.bInvisible || src.sprite == GetSpriteIndex('TNT1');
		A_SetRenderStyle(src.Alpha, src.GetRenderStyle());
		Translation = src.Translation;
		Vector3 to = lobby.Turned(src.pos);
		if ((to - pos).Length() > 1e-6) SetOrigin(to, true);
		wa = src.angle + lobby.user_yaw;
		Pose();
	}
	double BearingOf(Vector3 p) { return VectorAngle(p.x - pos.x, -K() * (p.z - pos.z)); }
	TextureID, bool Pic(int rot)
	{
		TextureID tex;
		bool mir;
		if (!src || !src.CurState) return tex, false;
		[tex, mir] = src.CurState.GetSpriteTexture(rot, 0, (0, 0), src.sprite, src.frame);
		return tex, mir;
	}
	int Rot16() { return int(((SpriteAngle + 202.5) % 360 + 360) % 360 / 22.5) % 16; }

	// The card turned toward the eye about its up axis (+y from its feet on the wall), leaning near
	// its axis; its pivot moved so that its lowest row is at the wall and the sprite's origin at its feet
	void Pose()
	{
		Actor cam = players[consoleplayer].camera;
		if (!cam) return;
		Vector3 eye = (cam.pos.xy, cam.player ? cam.player.viewz : cam.pos.z + cam.height / 2);
		double k = K();
		Vector3 base = pos;
		Vector3 d = eye - base;
		double dl = d.Length();
		eyeAxis = dl > 1e-6 ? acos(clamp(d.y / dl, -1, 1)) : 0;
		if (!posed || eyeAxis >= LEAN_HOLD)
		{
			double b = (!posed && eyeAxis < LEAN_HOLD) ? bearing : BearingOf(eye);
			leanTo = VectorAngle(-cos(b), k * sin(b));
		}
		if (!posed) leanDir = leanTo;
		double leanTurn = clamp(Actor.DeltaAngle(leanDir, leanTo), -LEAN_STEP, LEAN_STEP);
		leanDir = Actor.Normalize180(leanDir + leanTurn);
		posed = true;
		bearing = VectorAngle(-cos(leanDir), sin(leanDir) / k);
		SpriteAngle = Actor.Normalize180(bearing + 180 - wa);
		double sb = sin(bearing), cb = cos(bearing);
		Vector3 col = (-sb, 0, -cb / k);
		double sx = col.Length();
		Vector3 l = (cos(leanDir), 0, sin(leanDir));
		lean = 0;
		if (dl > 1e-6 && d.y / dl > cos(LEAN_MIN))
		{
			double dy = d.y / dl, q = (l.x * d.x + l.z * d.z) / dl;
			double r = sqrt(dy * dy + q * q);
			if (r > cos(LEAN_MIN)) lean = atan2(q, dy) + acos(clamp(cos(LEAN_MIN) / r, -1, 1));
			lean = clamp(lean, 0, LEAN_MAX);
		}
		upDir = (0, cos(lean), 0) + l * sin(lean);
		Vector3 cg = (col.x / sx, col.z / sx, col.y / sx), ug = (upDir.x, upDir.z, upDir.y);
		Vector3 ng = ug cross cg;
		double bb = acos(clamp(ng.y, -1, 1)), aa, cc;
		if (sin(bb) > 1e-6)
		{
			aa = atan2(ng.x, ng.z);
			cc = atan2(cg.y, -ug.y);
		}
		else
		{
			aa = 270 - angle;
			cc = ng.y > 0 ? atan2(ug.x, cg.x) - aa : atan2(ug.x, cg.x) + aa;
		}
		angle = Actor.Normalize180(270 - aa);
		pitch = Actor.Normalize180(-bb);
		roll = Actor.Normalize180(-cc);
		Vector2 ss = src ? src.Scale : (1, 1);
		Scale = (sx * ss.x, -k * ss.y);
		Vector3 pv = Prev;
		ClearInterpolation();
		Prev = pv;
		TextureID tex;
		bool mir;
		[tex, mir] = Pic(Rot16());
		double below = 0, shift = 0;
		if (tex.IsValid())
		{
			Vector2 size = TexMan.GetScaledSize(tex), ofs = TexMan.GetScaledOffset(tex);
			below = max(0, size.y - ofs.y) * ss.y;
			shift = (mir ? -1 : 1) * (size.x - 2 * ofs.x) * ss.x;
		}
		feet = base + upDir * (k * below);
		WorldOffset = feet + col * shift - pos;
	}
}

// An unseen block where a solid fixed thing of U lies in T (its body along its up axis, +y out of its wall).
class AjarSideTwinBlock : Actor
{
	Default
	{
		+SOLID +NOGRAVITY +INVISIBLE +NOTONAUTOMAP +DONTTHRUST
		Radius 8;
		Height 8;
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

class AjarSideLobbyHandler : EventHandler
{
	AjarSideLobby lobby;
	Array<AjarSideTwin> twins;
	Array<Inventory> pu, pt;        // pick-ups: in U and their twins in T, pair by pair
	int quieted;                    // monsters of U that lost him as their target while he was in T (the tests)
	int madeTwins, madePairs, takenSync;

	const SILL_PUSH = 3.0;
	AjarSideTurn capped;            // the frame whose move caps his speed (A)
	int pushed;                     // tics he was carried off the sill (the tests)
	// standing still on the capped frame's sill in T (in its recess, the plane behind him, the sill under some of him):
	// carried on out over it
	void Sill(PlayerPawn mo)
	{
		let t = capped;
		if (!t || !mo || mo.player.cmd.forwardmove || mo.player.cmd.sidemove) return;
		Vector3 l = t.L(mo.pos);
		if (abs(l.z - t.user_fzs) > 0.01 || mo.pos.z > mo.floorz + 0.01) return;
		if (l.x < t.user_fx1 + t.user_dx || l.x > t.user_fx2 + t.user_dx) return;
		if (l.y < t.FramePlaneT() || l.y > t.user_oy + mo.radius) return;
		Vector3 v = t.LV(mo.vel);
		if (v.y >= SILL_PUSH) return;
		v.y = SILL_PUSH;
		mo.vel = t.LV(v);
		mo.player.vel = mo.vel.xy;
		pushed++;
	}

	static AjarSideLobbyHandler Get() { return AjarSideLobbyHandler(EventHandler.Find("AjarSideLobbyHandler")); }

	bool Ours(Actor a)
	{
		return a is "AjarSideTwin" || a is "AjarSideTwinBlock" || a is "AjarSideLobby" || a is "AjarSideTurn";
	}
	bool Twinned(Actor a)
	{
		for (int i = 0; i < twins.Size(); i++) if (twins[i] && twins[i].src == a) return true;
		return false;
	}
	bool Paired(Inventory a)
	{
		for (int i = 0; i < pu.Size(); i++) if (pu[i] == a || pt[i] == a) return true;
		return false;
	}
	// the T twin of a pick-up lying in U: the same thing at the turned place of its foot, out of the wall by 10, drawn
	// rolled a quarter
	Vector3 PairPlace(Inventory u)
	{
		Vector3 f = lobby.Turned(u.pos);
		return (f.x, f.y + 10, f.z - 8);
	}
	void MakePair(Inventory u)
	{
		let t = Inventory(Actor.Spawn(u.GetClass(), PairPlace(u)));
		if (!t) return;
		t.ClearCounters();
		t.bNoGravity = true;
		t.bRollSprite = true;
		t.bRollCenter = true;
		t.roll = 90;
		t.vel = (0, 0, 0);
		if (t is "Key") t.bSpecial = false;     // (TouchKeys)
		// what hovers over its foot (MAP22's soulsphere on the gallery) is drawn where the turned thing's middle is; what lies
		// (a key, a clip) is near enough as it is
		TextureID tex = t.CurState.GetSpriteTexture(0);
		if (tex.IsValid())
		{
			Vector2 off = TexMan.GetScaledOffset(tex), size = TexMan.GetScaledSize(tex);
			double mid = off.y - size.y / 2;
			if (mid > 16) t.WorldOffset = (0, lobby.K() * mid - 10, 8 - mid);
		}
		t.ClearInterpolation();
		pu.Push(u);
		pt.Push(t);
		madePairs++;
	}
	// The keys' twins in T. With am_showkeys_always the engine draws every Key that has its pick-up flag (bSpecial) on the
	// automap wherever it lies, +NOTONAUTOMAP or not: the key itself in U is shown, its twin has no flag and is not
	// (then.zs KeyByTime leaves a key alone whose flag is off). So it is taken here, by the engine's own measure of a touch
	// (P_CheckPosition: the boxes meet; P_TouchSpecialThing: not over his head, not 32 under his feet).
	void TouchKeys(PlayerPawn mo)
	{
		if (!mo || mo.health <= 0 || !mo.bPickup) return;
		for (int i = 0; i < pt.Size(); i++)
		{
			let k = pt[i];
			if (!k || k.Owner || !(k is "Key") || k.InStateSequence(k.CurState, k.FindState("HoldAndDestroy"))) continue;
			double reach = k.radius + mo.radius, up = k.pos.z - mo.pos.z;
			if (abs(k.pos.x - mo.pos.x) >= reach || abs(k.pos.y - mo.pos.y) >= reach || up > mo.height || up < -32) continue;
			k.Touch(mo);
		}
	}
	// blocks along the body of a solid fixed thing lying in T: its radius across, its height along +y (k times)
	void MakeBlocks(Actor a)
	{
		if (!a.bSolid) return;
		double k = lobby.K(), r = a.radius, len = a.height * k, zr = r / k;
		Vector3 f = lobby.Turned(a.pos);
		int n = max(1, int(ceil(len / (2 * r))));
		for (int i = 0; i < n; i++)
		{
			double y = f.y + min(len - r, r + 2 * r * i);
			let b = Actor.Spawn("AjarSideTwinBlock", (f.x, y, f.z - zr));
			if (!b) continue;
			b.A_SetSize(r, 2 * zr);
		}
	}

	override void WorldLoaded(WorldEvent e)
	{
		let li = ThinkerIterator.Create("AjarSideLobby");
		lobby = AjarSideLobby(li.Next());
		if (!lobby) return;
		let ti = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(ti.Next())) if (t.user_vcap > 0) capped = t;
		// the fixed things of the places the copies are made of
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> fixedOnes;
		while (a = Actor(it.Next()))
		{
			if (Ours(a) || a.player || a.bIsMonster || a.bCorpse || a is "Inventory" || a.bMissile || a.bInvisible) continue;
			if (a is "AjarDoor" || a is "AjarFrame") continue;
			if (a.sprite == Actor.GetSpriteIndex('TNT1') || !lobby.InScenery(a.pos)) continue;
			fixedOnes.Push(a);
		}
		for (int i = 0; i < fixedOnes.Size(); i++)
		{
			let tw = AjarSideTwin.Make(lobby, fixedOnes[i], true);
			if (tw) { twins.Push(tw); madeTwins++; }
			MakeBlocks(fixedOnes[i]);
		}
	}

	override void WorldTick()
	{
		if (!lobby) return;
		// monsters and pick-ups come to U (or are made there) at any time
		Vector3 c = ((lobby.user_ux1 + lobby.user_ux2) / 2, (lobby.user_uy1 + lobby.user_uy2) / 2, 0);
		double r = max(lobby.user_ux2 - lobby.user_ux1, lobby.user_uy2 - lobby.user_uy1);
		let bi = BlockThingsIterator.CreateFromPos(c.x, c.y, -1000, 4000, r, false);
		while (bi.Next())
		{
			Actor a = bi.thing;
			if (!a || Ours(a) || a.player || !lobby.InU(a.pos)) continue;
			if (a is "Inventory")
			{
				let inv = Inventory(a);
				if (!inv.Owner && !Paired(inv) && !(inv is "AjarSideShelfMega")) MakePair(inv);     // (the niche's: PlaceShelf)
			}
			else if ((a.bIsMonster || a.bCorpse) && !Twinned(a))
			{
				let tw = AjarSideTwin.Make(lobby, a, false);
				if (tw) { twins.Push(tw); madeTwins++; }
			}
		}
		// the twins stay while their sources are in U (a monster's leaves with it when it leaves U)
		for (int i = twins.Size() - 1; i >= 0; i--)
		{
			let tw = twins[i];
			if (tw && tw.src && (tw.fixed || lobby.InU(tw.src.pos))) continue;
			if (tw) tw.Destroy();
			twins.Delete(i);
		}
		TouchKeys(PlayerPawn(players[consoleplayer].mo));
		// the pairs: taken in one place, gone from the other; the one in T follows the one in U while it moves
		for (int i = pu.Size() - 1; i >= 0; i--)
		{
			bool gu = !pu[i] || pu[i].Owner != null || !lobby.InU(pu[i].pos), gt = !pt[i] || pt[i].Owner != null;
			if (gu || gt)
			{
				if (!gu) { pu[i].Destroy(); takenSync++; }
				if (!gt) { pt[i].Destroy(); takenSync++; }
				pu.Delete(i);
				pt.Delete(i);
				continue;
			}
			Vector3 to = PairPlace(pu[i]);
			if ((pt[i].pos - to).Length() > 1e-6) pt[i].SetOrigin(to, true);
		}
		// while he is in T, nothing of U keeps him as its target
		let mo = players[consoleplayer].mo;
		Sill(PlayerPawn(mo));
		if (mo && lobby.InT(mo.pos))
		{
			let mi = BlockThingsIterator.CreateFromPos(c.x, c.y, -1000, 4000, r, false);
			while (mi.Next())
			{
				Actor a = mi.thing;
				if (a && a.bIsMonster && a.target == mo && lobby.InU(a.pos))
				{
					a.target = null;
					a.lastheard = null;
					a.LastLookActor = null;
					quieted++;
				}
			}
		}
	}
}
