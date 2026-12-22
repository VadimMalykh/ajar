// MAP27's BLUE on its rack (PLAN.md, "MAP27: Doom's part follows its door, the full version, part 2", point 1; placed by
// tools/map_vacant.py, drawn by tools/gfx_rack27.py; the tests: map27test.zs MODE 7, 35, 36).
//   AjarOwnRack   on The Chasm's far platform, AFTER alone: a stand for one door. BLUE stands on it from the first tic. With
//       empty hands it is taken as any leaning door; with BLUE in hand and the rack empty it is put back; any other door
//       in hand: refused (RACK_SAYS), whether BLUE stands there or not.
//   BLUE hangs in the brass frame of the secret night room and in no other (OWN_SAYS: AjarHinge.Refuses).
//   AjarOwnLamp   the blue lamp: on the rack's head, and over that brass frame, and by the passage's mouth in
//       the gatehouse AFTER (these two args[0] 1: on an arm from the wall behind it).
//       Its glow is drawn larger the farther it is, so that it is seen as a light from across The Chasm.
class AjarOwnRack : Actor
{
	const SILL = 4;                      // (gfx_rack27.SILL)
	const RACK_SAYS = "This rack is the blue door's.\nThe %s door will not stand in it.";
	const OWN_SAYS = "The blue door goes in its own frame.\nIt will not hang in this one.";
	const BLUE = 2;
	AjarDoor door;                       // BLUE while it stands here
	bool ready;
	int takes, puts, refusals;           // (the tests)
	Default
	{
		Radius 20;
		Height 112;
		+NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJ7R A -1;
		Stop;
	}
	static bool IsOwn(AjarDoor d) { return d && d.args[1] == BLUE && !d.IsOld() && !AjarHinge.Num(d); }
	static AjarOwnRack Get()
	{
		let it = ThinkerIterator.Create("AjarOwnRack");
		return AjarOwnRack(it.Next());
	}
	// BLUE as the level begins, and the two posts as solid bodies
	override void Tick()
	{
		Super.Tick();
		if (!ready)
		{
			ready = true;
			let it = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(it.Next())) if (IsOwn(d) && !d.frame && !d.carried) Stand(d);
			for (int s = -1; s <= 1; s += 2)
			{
				Vector2 p = pos.xy + AngleToVector(angle + 90, 40.5 * s);
				Actor.Spawn("AjarOwnPost", (p, pos.z));
			}
		}
		if (door && (door.carried || door.frame)) door = null;
	}
	void Stand(AjarDoor d)
	{
		d.carried = false;
		d.frame = null;
		d.SetOrigin((pos.xy + AngleToVector(angle, 2), pos.z + SILL), false);
		d.angle = angle;
		d.Show();
		door = d;
	}
	override bool Used(Actor user)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || (user.pos.xy - pos.xy).Length() > 112) return false;      // (a press that came through a doorway: hands do not reach)
		return UseRack(h, self, user);
	}
	// USE at the rack or at BLUE on it (AjarHandler.TakeLeaning's hook, FromRack). True: answered here
	static bool UseRack(AjarHandler h, AjarOwnRack r, Actor user)
	{
		if (!h.carried)
		{
			if (!r.door) return false;
			let d = r.door;
			r.door = null;
			r.takes++;
			h.TakeLeaning(d, user);
			return true;
		}
		if (!IsOwn(h.carried))
		{
			r.refusals++;
			h.Say(String.Format(RACK_SAYS, h.carried.Label()));
			return true;
		}
		let d = h.carried;
		h.carried = null;
		r.Stand(d);
		r.puts++;
		h.PlaySet(user);
		h.Say("The " .. d.Label() .. " door stands in its rack.");
		return true;
	}
	static bool FromRack(AjarHandler h, AjarDoor d, Actor user)
	{
		if (!h.carried || !IsOwn(d) || d.frame) return false;
		let r = Get();
		if (!r || r.door != d) return false;
		return UseRack(h, r, user);
	}
	// AjarHinge.Refuses: BLUE at any frame but its own
	static bool RefusesFrame(AjarHandler h, AjarFrame f)
	{
		if (!IsOwn(h.carried) || !Get() || FarHome(h.carried, f)) return false;
		h.Say(OWN_SAYS);
		return true;
	}
	static bool FarHome(AjarDoor d, AjarFrame f) { return f.args[4] == 1 && f.args[1] == d.args[0] + AjarHinge.THEN_ID * AjarHinge.AFTER; }
}

class AjarOwnPost : Actor
{
	Default { Radius 5; Height 108; +SOLID +NOGRAVITY +INVISIBLE +DONTSPLASH +NOTELEPORT }
	States { Spawn: TNT1 A -1; Stop; }
}

class AjarOwnLamp : Actor
{
	const GLASS = 13;                    // the glass's middle, over its foot or out of the wall
	const LIGHT = 0x1038FF;
	const REACH = 176;
	const NEAR = 190;                    // the glow's own size up to here; beyond, as large to the eye as from here, almost
	Actor glow;
	Default { Radius 6; Height 20; +NOGRAVITY +NOBLOCKMAP +DONTSPLASH +NOTELEPORT +BRIGHT }
	States
	{
	Spawn:
		AJ7R B -1;
		Stop;
	Arm:
		AJ7R C -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0]) SetStateLabel("Arm");
	}
	Vector3 GlassAt() { return args[0] ? (pos.xy + AngleToVector(angle, GLASS), pos.z) : (pos.xy, pos.z + GLASS); }
	override void Tick()
	{
		Super.Tick();
		if (!glow) glow = Actor.Spawn("AjarOwnGlow", GlassAt());
		if (level.maptime % 35 == 1 || GetAge() < 2)
			A_AttachLight('own', DynamicLight.PointLight, LIGHT, REACH, REACH, DynamicLight.LF_ATTENUATE, args[0] ? (GLASS + 12, 0, 0) : (0, 0, GLASS));
		let mo = players[consoleplayer].mo;
		if (!glow || !mo) return;
		double d = (mo.pos.xy - pos.xy).Length(), k = 0.75 * max(1.0, d / NEAR * 0.7);
		glow.A_SetScale(min(k, 4.0));
		// (just before the globe, toward him: its small pale core shows on the blue)
		Vector3 g = GlassAt(), to = (mo.pos.xy, mo.pos.z + mo.player.viewheight) - g;
		if (to.Length() > 16) glow.SetOrigin(g + to.Unit() * 8, true);
	}
}
class AjarOwnGlow : Actor
{
	Default { Radius 2; Height 2; +NOGRAVITY +NOBLOCKMAP +NOINTERACTION +DONTSPLASH +BRIGHT +FORCEXYBILLBOARD RenderStyle "Add"; Alpha 0.8; }
	States { Spawn: AJ7R D -1; Stop; }
}
