#!/bin/bash
# The square with the bus seen from the same eight standpoints in every map and at every time that has it (task
# square-same, 2026-12-13; PLAN.md, "The square with the bus, compared across MAP10, MAP22, MAP28, MAP29 and MAP30"):
#   tools/square_shots.sh OUT          raw shots in OUT/raw, one contact sheet a time: OUT/sheet_AFTER.jpg, _NOW, _THEN,
#                                      _BEFORE (a row a map, the eight views across, each labelled)
#   PK3=/abs/ajar.pk3 CLASSIC=/abs/ajar-classic.pk3: the packages (default the checkout's build/; both must exist)
# The views are taken by the closing pictures' camera (tools/end_shots.sh: finale.zs AjarEndShot through the cvar
# ajar_endshot, no monsters, no HUD, the player invisible where he starts). That camera is put at any point of the map,
# so a time other than the map's first is reached by its place alone: each map's square at each time lies at the
# common frame's point plus that map's and time's offset (tools/squarecheck.py, PLACES, proved there by the bus). Its
# lights and skies are the sectors' own, so a time looks as it is built; what a script changes later (MAP29's
# morning, MAP22's turn) is not shown: MAP29 THEN is at night, as the map starts.
# The standpoints, in MAP22's NOW coordinates (the bus's south-west corner at (-400, 0), the south fence at y -640),
# at 41 over the floor (squarecheck's common frame):
#   1 mid N   the square's middle (-144, -330) facing north: the bus, behind it the lane's north side and the depot
#   2 mid S   the same, facing south: the fence and the gate
#   3 mid E   the same, facing east: the shelter, the east side
#   4 mid W   the same, facing west: the museum's side
#   5 lane S  the lane's middle (0, 400) facing south over the bus
#   6 lane W  the lane's west end (-600, 320) facing east along it
#   7 lane E  the lane's east end (600, 320) facing west along it
#   8 corner  the square's north-east corner (208, -24), by the bus and the shelter, facing the gate (112, -648): the
#             nearest point to the east pocket that sees the gate (from the pocket the shelter's back wall hides it)
#   ONLY="8 3" takes only those views again (the others' pictures in OUT/raw are kept for the sheets); SHEETS=1 takes
#   none and only makes the sheets again from OUT/raw
set -e -o pipefail
cd "$(dirname "$0")/.."
OUT="${1:?an output folder}"
mkdir -p "$OUT/raw"
OUT="$(cd "$OUT" && pwd)"
# map, time, offset x, offset y (squarecheck.PLACES)
PLACES="MAP30 AFTER 2176 -7488
MAP30 NOW 2176 704
MAP30 THEN 2176 8896
MAP30 BEFORE 2176 17088
MAP10 NOW 0 0
MAP22 NOW 0 0
MAP22 THEN 0 12288
MAP28 THEN 2176 5824
MAP29 THEN 2176 704
MAP29 NOW 2176 8896"
VIEWS="1 -144 -330 90 -4
2 -144 -330 270 -4
3 -144 -330 0 -4
4 -144 -330 180 -4
5 0 400 270 -6
6 -600 320 0 -4
7 600 320 180 -4
8 208 -24 261 -4"
LIST="$OUT/list.txt"
: > "$LIST"
while read -r map when ox oy; do
  while read -r v x y ang pit; do
    [ -z "$ONLY" ] || [[ " $ONLY " == *" $v "* ]] || continue
    echo "${map}_${when}_$v $map $((x + ox)),$((y + oy)),$ang,$pit view $v" >> "$LIST"
  done <<< "$VIEWS"
done <<< "$PLACES"
PK3="${PK3:-$PWD/build/ajar.pk3}"
CLASSIC="${CLASSIC:-$PWD/build/ajar-classic.pk3}"
if [ -z "$SHEETS" ]; then
  [ -f "$PK3" ] && [ -f "$CLASSIC" ] || { echo "no package at $PK3 or $CLASSIC"; exit 1; }
  PK3="$PK3" CLASSIC="$CLASSIC" LIST="$LIST" tools/end_shots.sh "$OUT/raw"
fi
# one sheet a time: a row a map (MAP30 first), the eight views across
NAME=([1]="mid N" [2]="mid S" [3]="mid E" [4]="mid W" [5]="lane S" [6]="lane W end" [7]="lane E end" [8]="NE corner to gate")
for when in AFTER NOW THEN BEFORE; do
  files=""
  labels=""
  while read -r map w ox oy; do
    [ "$w" = "$when" ] || continue
    for v in 1 2 3 4 5 6 7 8; do
      files="$files ${map}_${when}_$v.jpg"
      labels="$labels -label '$map $when $v ${NAME[$v]}' ${map}_${when}_$v.jpg"
    done
  done <<< "$PLACES"
  [ -n "$files" ] || continue
  docker run --rm --memory 3g --memory-swap 3g --user "$(id -u):$(id -g)" -v "$OUT":/o -w /o/raw --entrypoint sh \
    dpokidov/imagemagick -c "
      for f in $files; do [ -f \$f ] || magick -size 1024x640 xc:'#400' \$f; done
      montage $labels -tile 8x -geometry 400x250+3+3 -pointsize 15 -background '#222' -fill '#ddd' /o/sheet_$when.jpg"
  echo "$OUT/sheet_$when.jpg"
done
