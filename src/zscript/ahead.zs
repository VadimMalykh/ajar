// What an earlier go sees of a later one, played by the level (PLAN.md, "MAP33: the Pair behind bars, "the door
// hung for you"": the design, and the rough version). AjarThirdAhead things (20176; ajarthird.standin, .emptied):
//  * args[0] 0, THE LATER SELF BEHIND BARS. Two barred frames, args[1] (near: where go args[3] fights in the common
//    place) and args[2] (far: on the later go's way), and a Pair whose leaves lean by them. In every go before
//    args[4] the leaf that leans nearest the far frame hangs in it from the start ("as the later self will have left
//    it": not an act of anybody, in no record). While both leaves hang, self args[4] stands at this thing, seen through
//    the door, and fires at group args[3] while any of it lives. No monster and no actor aims through a door
//    (optics.zs), so the figure is only a figure, and the shots leave from the near side of the bars (AjarAheadGun):
//    real for the monsters, through the player as if they were not there. In go args[4] the leaf leans again (FirstDoors)
//    and the player does it, or not: nothing comes of it either way. No stand-in from then on.
//  * args[0] 1, EMPTIED: what lies to be picked up in this thing's sector is not seen before go args[4].

class AjarThirdAhead : AjarThirdMark {}

// The figure (an AjarGhost, so that no record takes it for the level's; nothing hits it).
class AjarAheadSelf : AjarGhost
{
	Default { -SHOOTABLE }
}

// Where its shots come from: before the near frame's bars. Nothing sees, hits or remembers it (a monster it hurts
// does not turn on it).
class AjarAheadGun : Actor
{
	int shots, hits, hitPlayer;     // (the tests)
	Default { Radius 2; Height 56; +NOBLOCKMAP +NOGRAVITY +INVISIBLE +NEVERTARGET +DONTTHRUST }
	States { Spawn: TNT1 A -1; Stop; }
}

// Its bullets' puff: it lets the shot through whoever is of the shooter's species (the gun takes the player's).
class AjarAheadPuff : BulletPuff
{
	Default { +MTHRUSPECIES }
}

extend class AjarTimeHandler
{
	AjarThirdAhead aheadMark;       // the stand-in's (one to a map)
	AjarAheadSelf aheadSelf;        // it, while the door is open in a go before its own
	AjarAheadGun aheadGun;
	const AHEAD_PACE = 4;           // a bullet each so many tics (the chaingun's)
	const AHEAD_CONE = 70;          // no farther to a side of the frame than this: what one behind it could hit

	// A go begins (ThirdBegin, ThirdNextGo), the doors as at the start.
	void AheadBegin()
	{
		AheadGone();
		aheadMark = null;
		let it = ThinkerIterator.Create("AjarThirdAhead");
		AjarThirdAhead a;
		while (a = AjarThirdAhead(it.Next()))
		{
			if (a.args[0] == 1) AheadEmptied(a);
			else if (tgo < a.args[4]) { aheadMark = a; AheadHang(a); }
		}
	}

	// The later self's leaf, hung. It is known at once (DoorSet), so it is in no log; `touched`, so that FirstDoors
	// leans it again before the later go.
	void AheadHang(AjarThirdAhead a)
	{
		AjarFrame f = Doors().FindFrame(a.args[2]);
		if (!f) return;
		int best = -1;
		for (int i = 0; i < dDoor.Size(); i++)
		{
			AjarDoor d = dDoor[i];
			if (!d || !d.IsPair() || d.frame || d.carried) continue;
			if (best < 0 || d.Distance2D(f) < dDoor[best].Distance2D(f)) best = i;
		}
		if (best < 0) return;
		DoorSet(best, f, false, dDoor[best].pos, dDoor[best].angle);
		dTouched[best] = 1;
	}

	void AheadEmptied(AjarThirdAhead a)
	{
		let it = ThinkerIterator.Create("Inventory");
		Inventory v;
		while (v = Inventory(it.Next()))
			if (!v.owner && !v.bDropped && v.CurSector == a.CurSector) v.bInvisible = tgo < a.args[4];
	}

	void AheadGone()
	{
		if (aheadSelf) aheadSelf.Destroy();
		if (aheadGun) aheadGun.Destroy();
		aheadSelf = null;
		aheadGun = null;
	}

	bool AheadOpen()
	{
		if (!aheadMark) return false;
		AjarFrame f = Doors().FindFrame(aheadMark.args[1]);
		return f && f.door && f.door.args[0] == aheadMark.args[2];
	}

	// (ThirdTick, after the common place's) It is there while the Pair is open, and fires while its group lives.
	void AheadTick(PlayerPawn mo)
	{
		if (!aheadMark || paradox) return;
		if (!AheadOpen()) { AheadGone(); return; }
		if (!aheadSelf)
		{
			static const string colours[] = { "AjarSelf1", "AjarSelf2", "AjarSelf3" };
			aheadSelf = AjarAheadSelf(Actor.Spawn("AjarAheadSelf", (aheadMark.pos.xy, aheadMark.floorz)));
			aheadSelf.A_SetTranslation(colours[clamp(aheadMark.args[4] - 1, 0, 2)]);
			aheadSelf.angle = aheadMark.angle;
			Line l = Doors().FindLine(aheadMark.args[1]);
			Vector2 n = (l.delta.y, -l.delta.x).Unit();         // out of the frame, into the room
			Vector2 p = l.v1.p + l.delta / 2 + n * (AjarLeafRoom.DEPTH + 4);
			aheadGun = AjarAheadGun(Actor.Spawn("AjarAheadGun", (p, l.frontsector.floorplane.ZAtPoint(p))));
			aheadGun.angle = VectorAngle(n.x, n.y);
			aheadGun.Species = mo.GetSpecies();
		}
		Actor m = AheadTarget();
		if (!m) { aheadSelf.frame = 0; aheadSelf.bBright = false; return; }
		int beat = ot % AHEAD_PACE;
		aheadSelf.frame = beat < AHEAD_PACE / 2 ? 5 : 4;        // PLAY F (the flash), E
		aheadSelf.bBright = beat < AHEAD_PACE / 2;
		if (beat) return;
		Vector3 d = m.pos + (0, 0, m.height / 2) - (aheadGun.pos + (0, 0, aheadGun.height / 2 + 8));
		double ang = VectorAngle(d.x, d.y), pitch = -atan2(d.z, max(1., d.xy.Length()));
		FTranslatedLineTarget hit;
		aheadGun.LineAttack(ang + frandom[AjarGhost](-2.8, 2.8), 8192, pitch, 5 * random[AjarGhost](1, 3), 'Hitscan',
			"AjarAheadPuff", 0, hit);
		aheadGun.A_StartSound("weapons/chngun", CHAN_WEAPON);
		// (the figure turned as its shots go: out of the near frame by so much, into the far one by as much)
		aheadSelf.angle = aheadMark.angle + Actor.DeltaAngle(aheadGun.angle, ang) / 2;
		aheadGun.shots++;
		if (hit.linetarget && hit.linetarget.player) aheadGun.hitPlayer++;
		else if (hit.linetarget && hit.linetarget.bIsMonster) aheadGun.hits++;
	}

	// The nearest living monster of its group that the near frame looks onto.
	Actor AheadTarget()
	{
		Actor best = null;
		double bd = 1e12;
		for (int i = 0; i < cmMon.Size(); i++)
		{
			Actor a = cmMon[i];
			if (!a || cmPart[i] != aheadMark.args[3] || a.health <= 0) continue;
			Vector2 d = a.pos.xy - aheadGun.pos.xy;
			if (abs(Actor.DeltaAngle(aheadGun.angle, VectorAngle(d.x, d.y))) > AHEAD_CONE) continue;
			double l = aheadGun.Distance3D(a);
			if (l < bd && aheadGun.CheckSight(a)) { bd = l; best = a; }
		}
		return best;
	}
}
