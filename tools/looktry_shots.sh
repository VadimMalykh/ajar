#!/bin/bash
# The look try-out's pictures (tools/looktry.py; a try-out, not a level of the game): builds the try-out package
# (AJAR_LOOKTRY=1: the four maps TRY10D, TRY10I, TRY04D, TRY04I, their MAPINFO and the tour LookTryTour) into <dir>,
# runs each map's tour under Xvfb (-nomonsters, one screenshot a view) and makes <dir>/MAP10/doom_NN.jpg, inst_NN.jpg,
# views.txt (the same for MAP04) and <dir>/sheet_MAP10.jpg, sheet_MAP04.jpg. <dir> is an absolute folder off the /data
# disk (the scratchpad); the raw screenshots go to <dir>/raw and are deleted once converted, the logs to <dir>/logs.
#   tools/looktry_shots.sh <abs dir> [<ajar.pk3>]      (the game's package, default <dir>/ajar.pk3: a copy of a built one,
#                                                      for the Institute's textures; it is read, not changed)
# LEVELS="TRY10I" shoots those alone (the sheets are made from what is in <dir>/raw).
set -e -o pipefail
cd "$(dirname "$0")/.."
ROOT="$PWD"
O="${1:?usage: tools/looktry_shots.sh <abs dir> [ajar.pk3]}"
PK3="${2:-$O/ajar.pk3}"
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
U="$(id -u):$(id -g)"
mkdir -p "$O/raw" "$O/logs"
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v /opt/gzdoom:/opt/gzdoom:ro \
  -v "$IWAD":/iwad/doom2.wad:ro -v "$O":/o -w /w ajar-tools python3 tools/looktry.py build /o/looktry.pk3 | grep -v "^    looktry: " || true
for lv in ${LEVELS:-TRY10D TRY10I TRY04D TRY04I}; do
  rm -rf "$O/raw/$lv"; mkdir -p "$O/raw/$lv"
  docker run --rm -v "$PK3":/pk/ajar.pk3:ro -v "$O/looktry.pk3":/pk/looktry.pk3:ro -v "$O/$lv.cfg":/pk/tour.cfg:ro \
    -v /opt/gzdoom:/opt/gzdoom:ro -v "$IWAD":/iwad/doom2.wad:ro -v "$O/raw/$lv":/out -e HOME=/tmp/home \
    -e LD_LIBRARY_PATH=/opt/gzdoom -e LIBGL_ALWAYS_SOFTWARE=1 ajar-tools bash -c "mkdir -p \$HOME; cd /out; \
    timeout ${TIMEOUT:-400} xvfb-run -a -s '-screen 0 1024x640x24' /opt/gzdoom/gzdoom -iwad /iwad/doom2.wad \
    -file /pk/ajar.pk3 /pk/looktry.pk3 -nosound -nomonsters -shotdir /out +vid_preferbackend 1 +vid_fullscreen 0 \
    +set ajar_autotest 1 +map $lv +exec /pk/tour.cfg > /out/log.txt 2>&1; echo $lv exit=\$?; chmod -R a+rw /out"
  cp "$O/raw/$lv/log.txt" "$O/logs/$lv.txt"
  echo "$lv: $(ls "$O/raw/$lv"/Screenshot_*.png 2>/dev/null | wc -l) screenshots"
  grep -E "looktry .*done|rror|nvalid|Unknown" "$O/logs/$lv.txt" | head -20 || true
done
docker run --rm -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$O":/o -w /w ajar-pil \
  python3 tools/looktry.py sheets /o/raw /o
[ -n "$KEEP_RAW" ] || rm -rf "$O/raw"
