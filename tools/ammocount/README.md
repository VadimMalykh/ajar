# MAP30's ammunition count: the scripts as the task left them

The scripts of the task `map30-ammo-count` (2026-12-24), behind PLAN.md's section "MAP30's ammunition counted against its
monsters". Kept as written for that one count: not tidied, not run by any build or check, and their paths are those of
the task's scratch folder, which is gone. `count.py` (things and monsters by area), `route.py` (what is on the way, aside
or hidden), `sim.py` (the walk reckoned for a player of a given aim), `opts*.py` (the options). Whoever builds one of the
options, or counts another map, starts from these and puts the paths right.

Since 2026-12-25 (task `map30-ammo-way`) they find each other in their own folder and read the map from `$AMMO_S/w/textmap` (the
TEXTMAP lump of maps/MAP30.wad in the package), `runs.py` and `tab.py` the fought runs from `$AMMO_RUNS/run*/log.txt`; run in the
image as `AMMO_S=... pypy3 tools/ammocount/opts3.py x`. `asbuilt.py` counts the map as it is (since
2026-12-26 without that task's changes, on Vadim's word: PLAN.md, the section "the pistol-start changes taken out again"), and what its mend would give.

**MAP29's** (task `map29-ammo-count`, 2026-12-25): `map29.py` alone, by the same method (its geometry is `count.py`'s, copied), and
`map29runs.py` for its fought runs. They touch none of the files above. In the `ajar-tools` image, `tools/ammocount` mounted at /a:
`python3 /a/map29.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map29.py table | items | monsters | walk | sim | edge | mend`
(what each prints is at its top); `python3 /a/map29runs.py <out of tools/fought.sh MAP29 52>`.

**MAP27's** (task `map27-ammo-count`, 2026-12-25): `map27.py` (it takes the geometry from `map29.py`) and `map27runs.py` for its fought runs. MAP27
is in the classic package. In the same image: `python3 /a/map27.py extract <ajar-classic.pk3> <textmap>` once, then with `TM=<textmap>`
`python3 /a/map27.py table | items | monsters | stops | walk | sim | start | mend | route`; its option 1b
lay in the map from 2026-12-25 to 12-26, and `mend` reckons it again as an option; `python3 /a/map27runs.py <out of tools/fought.sh MAP27 56>`.

**MAP22's** (task `map22-ammo-count`, 2026-12-25): `map22.py` (its geometry is `map29.py`'s, imported) and `map22runs.py` (with `map29runs.py`'s parse).
Run as MAP29's: `python3 /a/map22.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map22.py turn | parts | items | monsters | walk |
sim | places | skills | mend` (`ORDER=best|walk|worst`, `MORE=1` with the optional parts, `COME=0` with NOW's standing companies left where they stand);
`needs` asks the door model and wants `tools/` mounted at /tools. `python3 /a/map22runs.py <out of tools/fought.sh MAP22 58> [areas]`.

**MAP21's** (task `map21-ammo-count`, 2026-12-25): `map21.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, both imported) and `map21runs.py` for its fought runs.
Run as MAP22's: `python3 /a/map21.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map21.py table | items | monsters | walk | sim | stops |
orders | mend | places | skills` (`ORDER=walk|model|best|worst`, `CYBER=0` with the cyberdemon left alive, `MORE=1` with the open side rooms, `COME=1` with the bay's and optics'
companies come out to the corridor); `python3 /a/map21runs.py <out of tools/fought.sh MAP21 50> [fights]`. The map is short; the two things of the task `map21-pistol-start`
(`BUILT`) lay in the level from 2026-12-25 to 12-26, and `mend` reckons it as it is and with them.

**MAP28's** (task `map28-ammo-count`, 2026-12-25): `map28.py` (its geometry is `map29.py`'s, imported) and `map28runs.py` (with `map29runs.py`'s parse).
Run as MAP29's: `python3 /a/map28.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map28.py table | items | monsters | walk | sim |
places | start | edge | mend` (`ORDER=walk|green|violet`, the last part's three orders; `HALL=1`, `ASIDE=1`, `SECRETS=1` with what lies off the way, `STAND=1` with
NOW's companies met where they stand); `needs` asks the last part's model and wants `tools/` mounted at /tools. `python3 /a/map28runs.py <out of tools/fought.sh MAP28 54>`.
Its mend 2 (a plasma rifle, three cell packs, a box of shells; `BUILT`) lay in the level from 2026-12-25 to 12-26 (task `map28-pistol-start`): `mend` prints the
level as it is beside the level with the five; cells count when there is a gun for them.

**MAP17's** (task `map17-ammo-count`, 2026-12-25): `map17.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, both imported) and `map17runs.py` for its fought runs.
Run as MAP21's, on either package: `python3 /a/map17.py extract <ajar-classic.pk3 or ajar.pk3> <textmap>` once (the classic one has the gallery and the canteen, as he plays it), then with
`TM=<textmap>` `python3 /a/map17.py table | items | monsters | walk | sim | orders | lever | without | places | skills` (`ORDER=walk|best|worst`, `RING=kiln|labelling|both`, `LEVER=red|none|late` with
the STORES lever pulled, `COME=1` with the wing's company come out at steel door B, `FAR=345` with what lies far off his way left lying, `BESIDE=0` with the launcher overlooked);
`python3 /a/map17runs.py <out of tools/fought.sh MAP17 20> [fights]`.

**MAP23's** (task `map23-ammo-count`, 2026-12-25): `map23.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, both imported) and `map23runs.py` for its fought runs (with `map29runs.py`'s parse).
Run as MAP21's: `python3 /a/map23.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map23.py table | items | monsters | walk | sim | orders | stops | ways | places | skills |
built | mend` (`WHO=come|seen|forced`: the whole house woken by his first shot, as it is; only those he sees; only the ambushes and the places he walks through; `ORDER=walk|best|worst`, `FLYERS=1` with the big run's flyers
drawn into the yard, `LATE=0` with the north rooms' company in the hall as well, `MORE=1` with the open rooms, `EDGE=1` for the worst aim never short in any order, slow); `needs` asks the door model for each of the 20 orders and wants `tools/` mounted at /tools (4 minutes).
`python3 /a/map23runs.py <out of tools/fought.sh for MAP23> [fights]`. The plasma rifle and cell pack of the task `map23-pistol-start` (`BUILT`)
lay in the hall from 2026-12-25 to 12-26: `built` reckons the map as it is and with them, `mend` every option on the map as it is.

**MAP24's** (task `map24-ammo-count`, 2026-12-25): `map24.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, the shortest way on foot `map27.py`'s, all imported); no runs file yet.
Run as MAP17's, on the plain package (the classic one has no MAP24): `python3 /a/map24.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map24.py route | table | items | monsters | walk | sim |
orders | strict | off | places | skills` (`ORDER=walk|best|worst`, `HALL=way|first|come` for where the hall NOW is met, `FAR=320`, `KNOWN=1`, `SOULS=1`, `BARS=0`); `needs` asks the door model which orders are open and wants `tools/` mounted at /tools.

**MAP20's** (task `map20-ammo-count`, 2026-12-25): `map20.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, the shortest way `map27.py`'s on a grid of 16, all imported; its own: the water, each piece of the way at its basins' levels); no runs file yet.
Run as MAP24's, on either package (the classic one has the cistern's wing): `python3 /a/map20.py extract <ajar.pk3 or ajar-classic.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map20.py route | table | items | monsters | walk | sim |
orders | strict | mend | off | places | skills` (`ORDER=walk|best|worst`, `FAR=320`, `KNOWN=1`, `SOULS=1`, `DOCK=1` with the quay's few come out into the yard, `HEAR=1` with the upper floor's come into the corridor, `DROWN=1` with the cells' company drowned, `MORE=1` with what lies off the way).
1,024 orders: `strict` and `mend` take 5 to 10 minutes each.

**MAP19's** (task `map19-ammo-count`, 2026-12-26): `map19.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, the shortest way `map27.py`'s on a grid of 16, all imported); no runs file yet.
Run as MAP24's, on the plain package (the classic one has no MAP19): `python3 /a/map19.py extract <ajar.pk3> <textmap>` once, then with `TM=<textmap>` `python3 /a/map19.py route | table | items | monsters | walk | sim |
orders | strict | mend | off | places | skills` (`ORDER=walk|best|worst`, `SET=1,2,3,4` for `mend`, `FAR=320`, `KNOWN=1`, `SEEN=1`, `COME=1` with each part's company come at his first shot there, `NEARBY=1` with the garden's met one by one, `CYBER=0`,
`RAISE=1` with the arch-viles' raised, `MORE=1` with the side rooms and secrets). 126 orders: under `pypy3` (the `ajar-build:2` image) `strict` takes 5 minutes, the others 1 to 3.
Its mend 1 (the backpack in the gallery, a plasma rifle in the east yard) and MAP20's (a plasma rifle and a box of shells on the walkway) stood in the maps for some hours on 2026-12-26 and were taken out again on Vadim's word (task `pistol-mends-out-19-20`): every command reads the map as it is, `mend` reckons what a mend would give.

**MAP25's** (task `fought-map25`, 2026-12-26): `map25.py` (the reckoning is `map22.py`'s `sim()`, the geometry `map29.py`'s, both imported; the points and the ways between them are read out of the fought walk's own list, `src/zscript/fought25.zs`, so it wants the repository's `src/` beside `tools/`: mount the worktree); no runs file yet.
Run on the classic package (Entryway is in it), under `python3` in `ajar-tools`: `docker run --rm --network none -u $(id -u):$(id -g) -e PYTHONDONTWRITEBYTECODE=1 -v $PWD:/w:ro -v $S:/s -e TM=/s/map25.txt ajar-tools python3 /w/tools/ammocount/map25.py <what>`: `extract <ajar-classic.pk3> <textmap>` once, then
`route | table | items | monsters | walk | sim | orders | needs | strict | off | places | skills` (`ORDER=walk|best|worst`, `COME=1` with all who stand in the spine come at his first leg in it NOW and at the vestibule's steps AFTER, `STEP=1` with what lies in the offices beside the spine stepped in for, `MORE=1` with every room off the way, `FAR=320`, `KNOWN=1`). 20 orders; `strict` takes 5 minutes, the others up to 1.
`needs` plays every order on the door model (`tools/puzzle25.py`) and asks at every part whether the regions that are Doom's are the count's. It has no `mend`: a count that comes out short is told, not mended (Vadim, 2026-12-26).
