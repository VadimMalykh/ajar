#!/bin/bash
# MAP25's AFTER look board (tools/look25_after.py; PLAN.md, "Look: MAP25's AFTER, the board"): photographs the board
# (MAP=MAP25 MODE=20, src/zscript/after25look.zs BoardViews, tools/smoke_MAP25_20.cfg and _20b.cfg: two shots a view,
# the later kept; first every view AFTER, then every view's NOW twin, every region taken; -nomonsters) of a built
# package into build/board25a/<name>/view_NN.jpg (AFTER) and build/board25a/<name>/now/view_NN.jpg (its NOW twin),
# 819 wide, with contact sheets build/board25a/sheet_<name>.jpg and sheet_<name>_now.jpg. The views by number:
# tools/board25a_views.py. The raw screenshots are deleted at once.
#   AJAR_QUICK=1 AJAR_AFTER25=1 AJAR_OUT=build/a1.pk3 ./build.sh; cp build/ajar-classic.pk3 build/classic-1.pk3
#   tools/board25a_shots.sh 1 build/a1.pk3                    (CLASSIC: build/classic-<name>.pk3 by default)
# Then tools/board25a_page.sh <outdir> puts the page together. build/board25a may be a link to a folder off the /data
# disk (the scratchpad): it is mounted by its real path.
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
name="$1"; pk3="$2"
[ -n "$name" ] && [ -f "$pk3" ] || { echo "usage: $0 <name> <pk3>"; exit 2; }
mkdir -p build/board25a
B="$(readlink -f build/board25a)"
raw="$B/raw_$name"
rm -rf "$raw" "$B/$name"; mkdir -p "$raw"
U="$(id -u):$(id -g)"
PK3="$pk3" CLASSIC="${CLASSIC:-build/classic-$name.pk3}" MAP=MAP25 MODE=20 EXTRA="-nomonsters" TIMEOUT=${TIMEOUT:-900} \
  ./tools/smoke.sh "$raw" | grep -E "board over|openDoorDone|rror|nvalid" || true
cp "$raw/log.txt" "$B/log_$name.txt" 2>/dev/null || true
shots=( $(ls "$raw"/Screenshot_*.png | sort) )
n=$(( ${#shots[@]} / 4 ))
mkdir -p "$raw/after" "$raw/now"
for ((i = 1; i < ${#shots[@]}; i += 2)); do
  k=$(( i / 2 ))
  if [ $k -lt $n ]; then mv "${shots[$i]}" "$raw/after/$(printf 'view_%02d.png' $k)"
  else mv "${shots[$i]}" "$raw/now/$(printf 'view_%02d.png' $((k - n)))"; fi
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  sh -c "python3 tools/board23_sheets.py views /b/raw_$name/after /b/$name /b/sheet_$name.jpg && \
         python3 tools/board23_sheets.py views /b/raw_$name/now /b/$name/now /b/sheet_${name}_now.jpg"
rm -rf "$raw"
echo "board $name: $(ls "$B/$name"/view_*.jpg | wc -l) views AFTER, $(ls "$B/$name/now"/view_*.jpg | wc -l) NOW"
