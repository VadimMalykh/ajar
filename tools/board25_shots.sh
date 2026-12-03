#!/bin/bash
# MAP25's look board (tools/look25.py): photographs the tour (MAP=MAP25 MODE=5, src/zscript/map25.zs Views,
# tools/smoke_MAP25_5.cfg, _5b.cfg, _5c.cfg, _5d.cfg and _5e.cfg: two shots a view, 276 views (188..231 the theatre's, the last 21
# the machine hall's and its surroundings', ledger25.zs MachineViews); the console cuts a line of more than
# about 4000 characters, so each file runs the next; a camera of its own, -nomonsters, each place THEN, NOW untaken, NOW
# taken) of a built package into build/board25/look<n>/view_NN.jpg, a contact sheet build/board25/sheet_look<n>.jpg,
# the look's own textures and sprites (the Institute's pictures AJ5Q, the pieces' aliases AJ5U, the things AJ5Z) in
# build/board25/tex_<n>/ with their sheet build/board25/tex_sheet_<n>.jpg, and the IWAD names Doom look n uses on
# build/board25/doom_sheet_<n>.jpg (when doom2.wad is there).
#   AJAR_QUICK=1 AJAR_LOOK25=1 AJAR_OUT=build/look1.pk3 ./build.sh; cp build/ajar-classic.pk3 build/classic1.pk3
#   flock build/.disklock tools/board25_shots.sh 1 build/look1.pk3          (CLASSIC: build/classic<n>.pk3)
#   0 and a package of the plain level with the tour's zscript: the plain level's views
# FROM=dir: the screenshots of a tour already run (Screenshot_*.png in dir). The views by number: map25.zs.
# build/board25 may be a link to a folder off the /data disk (the scratchpad): it is mounted by its real path.
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
n="$1"; pk3="$2"
mkdir -p build/board25
B="$(readlink -f build/board25)"
raw="$B/raw_$n"
rm -rf "$raw" "$B/look$n"; mkdir -p "$raw" "$B/look$n"
U="$(id -u):$(id -g)"
if [ -n "$FROM" ]; then cp "$FROM"/Screenshot_*.png "$raw"/
else PK3="$pk3" CLASSIC="${CLASSIC:-build/classic$n.pk3}" MAP=MAP25 MODE=5 EXTRA="-nomonsters" TIMEOUT=${TIMEOUT:-900} \
  ./tools/smoke.sh "$raw" | grep -E "tour over|rror|nvalid" || true
fi
# two shots a view: the later kept
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%02d.png' $((i / 2)))"
  i=$((i + 1))
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_$n" "/b/look$n" "/b/sheet_look$n.jpg"
rm -rf "$raw"
if [ "$n" != 0 ]; then
  rm -rf "$B/tex_$n"; mkdir -p "$B/tex_$n"
  (cd "$B/tex_$n" && unzip -q -j "$ROOT/$pk3" "textures/AJ5Q*" "textures/AJ5U*" "sprites/AJ5Z*" 2>/dev/null || true)
  docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
    python3 tools/board23_sheets.py swatches "/b/tex_$n" "/b/tex_sheet_$n.jpg"
  IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
  if [ -f "$IWAD" ]; then
    docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -v "$IWAD":/iwad/doom2.wad:ro \
      -w /w ajar-pil python3 tools/iwad_sheet.py /iwad/doom2.wad "/b/doom_sheet_$n.jpg" --look "$n"
  fi
fi
echo "look $n: $(ls "$B/look$n" | wc -l) views"
