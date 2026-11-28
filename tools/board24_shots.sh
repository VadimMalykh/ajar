#!/bin/bash
# MAP24's look board (tools/look24.py, PLAN.md "Look: MAP24, the endurance wing"): photographs the tour (MAP=MAP24
# MODE=5, src/zscript/map24.zs Tour, tools/smoke_MAP24_5.cfg: a camera of its own, the player at the start, the
# ordinary company cleared) of a built package into build/board24/look<n>/view_NN.jpg (819 wide, the test's text
# lines cropped off the top), a contact sheet build/board24/sheet_look<n>.jpg (each view's number on it), and the
# look's textures, flats and sprites in build/board24/tex_<n>/ with their sheet build/board24/tex_sheet_<n>.jpg.
#   AJAR_QUICK=1 AJAR_LOOK24=1 AJAR_OUT=build/look1.pk3 ./build.sh
#   flock build/.disklock tools/board24_shots.sh 1 build/look1.pk3       (0 and the plain package: the plain level;
#                                                                          mix: the game's own build, look24.MIX, as
#                                                                          chosen: into look4/, textures of all four)
#   AJAR_QUICK=1 AJAR_OUT=build/mix.pk3 ./build.sh; tools/board24_shots.sh mix build/mix.pk3
# FROM=dir: the screenshots of a tour already run (Screenshot_*.png in dir).
# build/board24 may be a link to a folder off the /data disk (the scratchpad): it is mounted by its real path.
#
# The views, by number (NOW's coordinates; THEN is y + 8192, BEFORE y + 16384; facing in degrees, east 0, north
# 90). A place shot at several times is BEFORE, THEN, NOW in that order (src/zscript/map24.zs PLACES5):
#   site      00-12 BEFORE   the yards, the piers 141-144 and the brass pier, the pit, the dig, the old building
#   lobby     13-20 THEN/NOW the mouth to frame A, the lobby, frame B, the test room; 21 NOW the brass door
#   hall      22-35 THEN/NOW along it both ways, bay C, the south wall, the hoist bay, the stair top, the gallery
#   water     36-37 THEN the pump bay; 38 NOW the cistern from its top step dry, 39 full (the valve opened THEN)
#   stores    40-41 THEN the store; 42-43 NOW the sump; 44-45 the strongroom; 46 THEN the sealed store;
#             47 BEFORE the cellar
#   plates    48-50 letter C; 51-52 the notice; 53-54 record A; 55-57 the plans; 58-59 the name; 60-63 the signs;
#             64-65 the pump; 66-67 the valve; 68-69 the hoist; 70-73 the charts
#   things    74-76 the watchers by frame A; 77 heaps BEFORE; 78-79 the hall's; 80 a barrow BEFORE; 81-82 the
#             hoist bay's
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
n="$1"; pk3="$2"
[ "$n" = mix ] && n=4
P="$n"; [ "$n" = 4 ] && P="[1234]"
mkdir -p build/board24
B="$(readlink -f build/board24)"
raw="$B/raw_$n"
rm -rf "$raw" "$B/look$n"; mkdir -p "$raw" "$B/look$n"
U="$(id -u):$(id -g)"
if [ -n "$FROM" ]; then cp "$FROM"/Screenshot_*.png "$raw"/
else PK3="$pk3" MAP=MAP24 MODE=5 TIMEOUT=${TIMEOUT:-900} ./tools/smoke.sh "$raw" | grep -E "tour over|rror|nvalid" || true
fi
# two shots a view: the later kept
i=0
for f in $(ls "$raw"/Screenshot_*.png | sort); do
  [ $((i % 2)) = 1 ] && mv "$f" "$raw/$(printf 'view_%02d.png' $((i / 2)))"
  i=$((i + 1))
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 tools/board23_sheets.py views "/b/raw_$n" "/b/look$n" "/b/sheet_look$n.jpg"
if [ "$n" != 0 ]; then
  rm -rf "$B/tex_$n"; mkdir -p "$B/tex_$n"
  (cd "$B/tex_$n" && unzip -q -j "$ROOT/$pk3" "textures/AJ4$P*" "flats/AJ4$P*" "sprites/AJ4[789]*" 2>/dev/null || true)
  docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
    python3 tools/board23_sheets.py swatches "/b/tex_$n" "/b/tex_sheet_$n.jpg"
fi
echo "look $n: $(ls "$B/look$n" | wc -l) views"
