#!/bin/bash
# MAP28's look board: every view of its seven view modes (MODE 6, 29, 8, 11, 12, 17, 28) of a built package, and
# contact sheets.
#   tools/board28_sheets.sh <ajar.pk3> <ajar-classic.pk3> <board dir> [mode...]
#     <board>/views/m<mode>/view_NNN.jpg   819 by 512, NNN the view's number in its mode, from 1 (the log's own + 1)
#     <board>/views/m<mode>/log.txt        the run's log (a line for each view, "Captured" after it)
#     <board>/sheets/sheet_NN.jpg          4 by 4, 1568 wide, over all the modes that are there; index.txt: a line a view
# With modes given only those are shot; the sheets are made of all that is in <board>. MODES="" makes the sheets alone.
# The packages and the board may be anywhere (the task's scratch folder); raw screenshots go as soon as a mode is
# converted. Ends with 1 when a mode has not its number of views (tools/board28_sheets.py, MODES) or not its end.
set -e -o pipefail
[ -f "$1" ] && [ -f "$2" ] && [ -n "$3" ] || { echo "usage: $0 <ajar.pk3> <ajar-classic.pk3> <board dir> [mode...]"; exit 2; }
pk3="$(readlink -f "$1")"; cl="$(readlink -f "$2")"
mkdir -p "$3"; B="$(readlink -f "$3")"
shift 3
[ $# -gt 0 ] && MODES="$*"
MODES="${MODES-6 29 8 11 12 17 28}"
cd "$(dirname "$0")/.."
ROOT="$PWD"
FONTS=/usr/share/fonts/truetype/dejavu            # (Pillow's own font has no Cyrillic: LINE 2's plate)
[ -d "$FONTS" ] && F="-v $FONTS:/fonts:ro"
pil() { docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b $F -w /w ajar-pil \
  python3 tools/board28_sheets.py "$@"; }
bad=0
for m in $MODES; do
  raw="$B/raw$m"
  rm -rf "$raw" "$B/views/m$m"; mkdir -p "$raw" "$B/views/m$m"
  DOCKER_ARGS="-v $(dirname "$pk3"):/pa:ro -v $(dirname "$cl"):/pc:ro" PK3="../pa/$(basename "$pk3")" \
    CLASSIC="../pc/$(basename "$cl")" TIMEOUT="${TIMEOUT:-1200}" MAP=MAP28 MODE="$m" ./tools/smoke.sh "$raw" > "$B/views/m$m/run.txt" 2>&1
  pil views "$m" "/b/raw$m" "/b/views/m$m" || bad=1
  rm -rf "$raw"
done
pil sheets /b/views /b/sheets
exit $bad
