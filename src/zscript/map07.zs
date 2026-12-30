// MAP07's garden wall between the lane and the court (tools/map_hinges7.py garden_wall; task map07-court-wall) and the glow
// of the Stray door that leans in the lane near it. A door's glow is a dynamic light (AjarDoor.Show), and GZDoom takes a
// light through every two-sided line in its reach: the building's front stood there one-sided and stopped it, the low
// wall does not, and a pale patch lay on the court's grass at the wall's foot. Nothing of a map stops a light but a
// one-sided line, which would hide what stands behind the wall. So the glow is there for who is on its side of the
// wall: full from the lane, gone from the court, the steps, the roof and the hill, changing over the stile's 16. From
// the lane the patch is not in view through the hole. From the court the lane's lit floor is, but only from close by the
// hole and looking back along the wall (within about 100 of it): there the lane shows without the glow.
class SmallHoursGlow : EventHandler
{
	const LANE = -1008;                // the wall's side to the lane; its side to the court 16 on
	double last;

	static double Share(Vector3 at)
	{
		if (at.y < 450) return 1;       // the yard looks up the lane
		return clamp((LANE + 16 - at.x) / 16., 0., 1.);
	}
	override void WorldTick()
	{
		Actor eye = players[consoleplayer].camera;
		if (!eye) return;
		double f = Share(eye.pos);
		bool again = f != last || level.maptime % 4 == 0;      // (Show attaches the glow anew whenever the door is shown)
		last = f;
		if (!again) return;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
		{
			if (d.frame || d.carried || d.bInvisible || d.glowR <= 0) continue;
			if (d.pos.x >= LANE || d.pos.x < -1168 || d.pos.y < 1500 || d.pos.y > 2000) continue;
			if (!d.Colour()) continue;      // (a door of no colour, blank.zs, hatch.zs: its own glow stays)
			Color g = AjarDoor.glow[d.Colour()];
			if (f <= 0) d.A_RemoveLight('glow');
			else d.A_AttachLight('glow', DynamicLight.PointLight, Color(int(g.r * f), int(g.g * f), int(g.b * f)), d.glowR, d.glowR, 0, (0, 0, 56));
		}
	}
}
