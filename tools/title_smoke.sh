#!/bin/bash
# The title's own smoke runs (look 1, the cell: its scene, src/zscript/title.zs AjarTitleScene; PLAN.md, "The title's
# scene, as built"). GZDoom from a cold start, as the game starts (no +map: the title map, gamestate GS_TITLELEVEL, the
# menu open over it by itself), headless as tools/smoke.sh runs a map, a cfg of console lines from tools/ or given as
# text. The log and any screenshots go to the out dir.
#   tools/title_smoke.sh <out dir> <cfg: tools/<name>.cfg, or the lines themselves> [gzdoom args]
# PK3 (default build/ajar.pk3; a path from the worktree, or an absolute one) is the package. TIMEOUT (default 500 s).
# BACKEND (default 1; 2: GLES, his renderer). W x H (default 1024 x 640). AUTOTEST (default 1; 0: MAP01's company in the
# title's hall stays, as in play, and the cfg says `set ajar_autotest 1` once the map is loaded to have the scene's log:
# the scene reads it every tic; the console's netevent is refused on a title map).
#   clock: W=640 H=400 TIMEOUT=600 tools/title_smoke.sh "$S/clock" title_scene_clock.cfg   three runs: at 30 s, then 120 s
#          after each run's end; the cell as before each, and after each
#   menu:  tools/title_smoke.sh "$S/menu" title_scene_menu.cfg   keys in the menu put the first run off; a run under the
#          options menu; a new game (map MAP01) in the middle of a run, and what is in MAP01 then (actorlist)
#   shots: AUTOTEST=0 BACKEND=2 TIMEOUT=170 tools/title_smoke.sh "$S/shots" title_scene_shots.cfg   one run, a picture
#          every 8 tics and one with the main menu over it; each picture's tic is the "title tic" line before its
#          "Captured" in log.txt
# Each line "AJARTEST <name>=pass|FAIL" is a check; "AJARTEST info title ..." says what the scene did and when.
set -e
cd "$(dirname "$0")/.."
OUT="${1:?out dir}"
CFG="${2:?cfg}"
shift 2
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
PK3="${PK3:-build/ajar.pk3}"
case "$PK3" in /*) ;; *) PK3="$PWD/$PK3" ;; esac
mkdir -p "$OUT"
find "$OUT" -maxdepth 1 -type f -delete
if [ -f "tools/$CFG" ]; then cp "tools/$CFG" "$OUT/run.cfg"; else printf '%s\n' "$CFG" > "$OUT/run.cfg"; fi
docker image inspect ajar-tools >/dev/null 2>&1 || docker build -q -t ajar-tools tools >/dev/null
docker run --rm --memory 3g --memory-swap 3g -v "$(dirname "$PK3")":/pk:ro -v /opt/gzdoom:/opt/gzdoom:ro \
  -v "$IWAD":/iwad/doom2.wad:ro -v "$OUT":/out -e HOME=/tmp/home -e LD_LIBRARY_PATH=/opt/gzdoom -e LIBGL_ALWAYS_SOFTWARE=1 \
  -e PK3="$(basename "$PK3")" -e ARGS="$*" -e TIMEOUT="${TIMEOUT:-500}" -e BACKEND="${BACKEND:-1}" -e W="${W:-1024}" \
  -e H="${H:-640}" -e AUTOTEST="${AUTOTEST:-1}" ajar-tools \
  bash -c 'mkdir -p $HOME; cd /out; timeout $TIMEOUT xvfb-run -a -s "-screen 0 ${W}x${H}x24" \
    /opt/gzdoom/gzdoom -iwad /iwad/doom2.wad -file /pk/$PK3 -nosound -shotdir /out \
    +vid_preferbackend $BACKEND +vid_fullscreen 0 +win_w $W +win_h $H +set ajar_autotest $AUTOTEST $ARGS +exec /out/run.cfg \
    > /out/log.txt 2>&1; echo "exit=$?"; chmod -R a+rw /out'
grep -E "AJARTEST [a-zA-Z0-9_]+=|rror|Unknown|nvalid" "$OUT/log.txt" || true
