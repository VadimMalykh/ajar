// MAP34's looks (tools/look34.py, AJAR_LOOK34; PLAN.md, "Look: MAP34 (started 2026-12-27)"): what stands and hangs in its
// rooms. Every picture is a model of tools/gfx_look34*.py, bound by the package's modeldef.look34; none of it has a body,
// is counted, or is read by a rule. With AJAR_LOOK34=0 the level has none of these things.
//
//  * Map34Dress (20480): a body of the look. args[0] the digit of the look it is drawn by (0: the base, 1..3), args[1] its
//    place in that look's list (the sprite J4<digit><A..D>, the frame A..Z), args[2] 1 lit whatever the room's light, 2 glass
//    (its skin's own clearness), args[4] 1 THEN
//  * Map34DressFar (20486): the same for a body that reaches more than 64 from its place (drawn while any sector within
//    320 is seen, not only its own)
//  * Map34Wheel (20481): the same, the feed's hand wheel: THEN it turns half round when the valve's cause (tid CAUSE)
//    is set and back when it is set back
//  * Map34Bones (20482): the same, the creature's bones: seen while spec.zs's AjarSpecBones lie there, whose own picture is hidden
//  * Map34FarBoard (20483): the crew board on F's wall, larger, its six rows alone; its lamps by rig.zs as every crew board's
//  * Map34Leak (20484): drops from its place to the floor. Neither it nor Map34Drop is named Ajar.. and both are what slow.zs
//    slows (no blockmap, not solid, not shot, tics running): in the slow hall they run one tic in four by the hall's own rule,
//    and with the zone off (netevent slow_off) they run as drops do
//    args[0] 1: grain out of a torn sack (Map34Grain, look 2), by the same rule
//    args[0] 3: sparks (Map34Spark, look 3's broken lamp fitting), by the same rule
//  * Map34ArmsShow (20485): args[0] the place on the hatch's shelf or the rack whose weapon it shows (Map34Arms.Shown), full size

class Map34Dress : Actor
{
	Default
	{
		Radius 8; Height 16;
		+NOGRAVITY +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION +DONTSPLASH
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	Looks:                      // only so that these are loaded
		J40A A 0; J40B A 0; J40C A 0; J40D A 0;
		J41A A 0; J41B A 0; J42A A 0; J42B A 0; J43A A 0; J43B A 0;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const string bank[] = { "A", "B", "C", "D" };
		sprite = GetSpriteIndex(String.Format("J4%d%s", args[0], bank[clamp(args[1] / 26, 0, 3)]));
		frame = args[1] % 26;
		if (args[2] == 1) bBright = true;
		if (args[2] == 2) A_SetRenderStyle(1.0, STYLE_Translucent);
	}
}

class Map34DressFar : Map34Dress { Default { RenderRadius 320; } }

class Map34Wheel : Map34Dress
{
	const CAUSE = 41;           // (tools/map_spec.py)
	const TURN = 35;            // tics for its half turn
	AjarThenCause c;
	double at;
	override void Tick()
	{
		Super.Tick();
		if (!args[4]) return;               // NOW: rusted where it is
		if (!c)
		{
			let tn = AjarThenHandler.Get();
			if (tn) c = tn.FindCause(CAUSE);
			if (!c) return;
			at = c.setting * 180;
		}
		double to = c.setting * 180;
		if (at != to) at = at < to ? min(to, at + 180. / TURN) : max(to, at - 180. / TURN);
		if (roll != at) A_SetRoll(at, SPF_INTERPOLATE);
	}
}

class Map34Bones : Map34Dress
{
	override void Tick()
	{
		Super.Tick();
		let it = ThinkerIterator.Create("AjarSpecBones");
		Actor b, one;
		while (b = Actor(it.Next())) { b.bInvisible = true; one = b; }
		bInvisible = !one;
	}
}

class Map34FarBoard : AjarCrewBoard
{
	Default { Scale 0.66666667; +BRIGHT }
	States { Spawn: J4FB A -1; Stop; }
	// (tools/gfx_look34.py: FAR_W, FAR_H, FAR; map units, so the lamps' scale is theirs over AjarCrewLamp's 12)
	override double, double BoardSize() { return 546, 190; }
	override double, double RowsAt() { return 13, 29; }
	override double, double LampAt() { return 516, 24; }
	override double RowMiddle() { return 10.5; }
	override double Unit() { return 1; }
}

class Map34Leak : Actor
{
	Default { Radius 2; Height 2; +NOGRAVITY +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION +DONTSPLASH }
	States
	{
	Spawn:
		TNT1 A 5 { Spawn("Map34Drop", pos); }
		Loop;
	Grain:
		TNT1 A 2 { Spawn("Map34Grain", pos); }
		Loop;
	Sparks:
		TNT1 A 3 { Spawn("Map34Spark", pos); }
		Loop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Grain");
		if (args[0] == 3) SetStateLabel("Sparks");
	}
}

class Map34Drop : Actor
{
	Default
	{
		Radius 2; Height 4; Scale 0.5; Gravity 1.0;
		+NOBLOCKMAP +DONTTHRUST +NOTELEPORT +DONTSPLASH +THRUACTORS +BRIGHT
	}
	States
	{
	Spawn:
		J4DR A 1 { if (pos.z <= floorz) { bNoGravity = true; vel = (0, 0, 0); SetStateLabel("Splash"); } }
		Loop;
	Splash:
		J4DR BCD 2;
		Stop;
	}
}

class Map34Spark : Actor     // look 3's, from a broken lamp fitting: lighter than a drop, each a little off the last one's line
{
	Default
	{
		Radius 2; Height 4; Scale 0.5; Gravity 0.35;
		+NOBLOCKMAP +DONTTHRUST +NOTELEPORT +DONTSPLASH +THRUACTORS +BRIGHT
	}
	States
	{
	Spawn:
		J4SP A 1 { if (pos.z <= floorz) { bNoGravity = true; vel = (0, 0, 0); SetStateLabel("Splash"); } }
		Loop;
	Splash:
		J4SP BC 3;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		vel = (frandom[Map34Spark](-0.45, 0.45), frandom[Map34Spark](-0.45, 0.45), 0);
	}
}

class Map34Grain : Map34Drop           // look 2's (tools/gfx_look34_2.py draws it)
{
	Default { Scale 0.4; }
	States
	{
	Spawn:
		J4GR A 1 { if (pos.z <= floorz + 7) { bNoGravity = true; vel = (0, 0, 0); SetStateLabel("Splash"); } }
		Loop;
	Splash:
		J4GR BCD 2;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		bXFlip = random[Map34Grain](0, 1);       // (no two pinches alike down the string)
	}
}

class Map34ArmsShow : Actor
{
	Default { Radius 8; Height 16; +NOGRAVITY +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: TNT1 A -1; Stop; }
	class<Weapon> showing;
	override void Tick()
	{
		Super.Tick();
		let a = Map34Arms.Get();
		class<Weapon> c = a ? a.Shown(args[0]) : null;
		if (c == showing) return;
		showing = c;
		if (!c) { sprite = GetSpriteIndex('TNT1'); frame = 0; return; }
		State st = GetDefaultByType(c).SpawnState;
		if (st) { sprite = st.sprite; frame = st.Frame; }
	}
}
