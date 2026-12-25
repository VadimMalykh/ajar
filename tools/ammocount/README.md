# MAP30's ammunition count: the scripts as the task left them

The scripts of the task `map30-ammo-count` (2026-12-24), behind PLAN.md's section "MAP30's ammunition counted against its
monsters". Kept as written for that one count: not tidied, not run by any build or check, and their paths are those of
the task's scratch folder, which is gone. `count.py` (things and monsters by area), `route.py` (what is on the way, aside
or hidden), `sim.py` (the walk reckoned for a player of a given aim), `opts*.py` (the options). Whoever builds one of the
options, or counts another map, starts from these and puts the paths right.

**MAP29's** (task `map29-ammo-count`, 2026-12-25): `map29.py` alone, by the same method (its geometry is `count.py`'s, copied), and
`map29runs.py` for its fought runs. They touch none of the files above. In the `ajar-tools` image, `tools/ammocount` mounted at /a:
`python3 /a/map29.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map29.py table | items | monsters | walk | sim | edge | mend`
(what each prints is at its top); `python3 /a/map29runs.py <out of tools/fought.sh MAP29 52>`.
