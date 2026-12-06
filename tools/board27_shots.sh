#!/bin/bash
# MAP27's eve, its own things: the board's photographs (tools/eve27.py, tools/board27_page.py; PLAN.md, "MAP27: the
# eve's own things, the board (built 2026-12-06)"). Runs MAP=MAP27 MODE=9 (every view, tools/smoke_MAP27_9.cfg: one
# shot a view) on a package and its classic package and keeps the board's views (board27_page.VIEWS: 76 to 103) as
# <board>/<name>/view_NNN.jpg; the raw screenshots are deleted at once. Packages and board may be anywhere (the
# scratchpad): each is mounted by its folder.
#   AJAR_QUICK=1 AJAR_OUT=/tmp/.../ajar.pk3 tools/build.py              (the sprites are in every build)
#   AJAR_CLASSIC_OUT=... AJAR_THINGS27=0 tools/classic.py               -> off     (the level as it was)
#   AJAR_CLASSIC_OUT=... AJAR_THINGS27=G1,G2,...,G13 tools/classic.py   -> groups  (every room's things, no M row)
#   AJAR_CLASSIC_OUT=... AJAR_THINGS27=1 tools/classic.py               -> all
#   tools/board27_shots.sh off <ajar.pk3> <classic-off.pk3> <board>; ... groups ...; ... all ...
#   docker ... ajar-pil python3 tools/board27_page.py page <board>
# PAGE=tools/board27d_page.py: the door's tests' board instead (its VIEWS, 111 to 143: AJAR_DOORTEST27, tools/eve27.py
# doortests; runs off, log1 (A,B,C), log2 (A2,B,C)). TIMEOUT (seconds, default 900): MODE 9 shoots 144 views.
# The store's board (eve27.STORE, AJAR_STORE27): SHOTS=store_shots tools/board27_shots.sh s<idea> <ajar.pk3 of the idea>
#   <classic.pk3 of the idea> <board>; then board27_page.py store_page <board>, store_sheet <board> <sheet.jpg>
set -e -o pipefail
name="$1"; B="$4"
[ -n "$name" ] && [ -f "$2" ] && [ -f "$3" ] && [ -n "$B" ] || { echo "usage: $0 <name> <ajar.pk3> <classic.pk3> <board dir>"; exit 2; }
pk3="$(readlink -f "$2")"; cl="$(readlink -f "$3")"
mkdir -p "$B"; B="$(readlink -f "$B")"
[ -n "$LOGS" ] && LOGS="$(readlink -f "$LOGS")"
cd "$(dirname "$0")/.."
ROOT="$PWD"
raw="$B/raw_$name"
rm -rf "$raw" "$B/$name"; mkdir -p "$raw"
U="$(id -u):$(id -g)"
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
docker image inspect ajar-tools >/dev/null 2>&1 || docker build -q -t ajar-tools tools >/dev/null
docker run --rm --memory 3g --memory-swap 3g -v "$ROOT":/work:ro -v /opt/gzdoom:/opt/gzdoom:ro -v "$IWAD":/iwad/doom2.wad:ro \
  -v "$(dirname "$pk3")":/pa:ro -v "$(dirname "$cl")":/pc:ro -v "$raw":/out -e HOME=/tmp/home \
  -e LD_LIBRARY_PATH=/opt/gzdoom -e LIBGL_ALWAYS_SOFTWARE=1 -e PK3="$(basename "$pk3")" -e CL="$(basename "$cl")" \
  -e TIMEOUT="${TIMEOUT:-900}" ajar-tools \
  bash -c 'mkdir -p $HOME; cd /out; timeout ${TIMEOUT} xvfb-run -a -s "-screen 0 1024x640x24" \
    /opt/gzdoom/gzdoom -iwad /iwad/doom2.wad -file /pa/$PK3 /pc/$CL -nosound -shotdir /out \
    +vid_preferbackend 1 +vid_fullscreen 0 +set ajar_autotest 9 +map MAP27 +exec /work/tools/smoke_MAP27_9.cfg \
    > /out/log.txt 2>&1; echo "exit=$?"; chmod -R a+rw /out'
grep -E "map27Done|rror|nvalid" "$raw/log.txt" || true
L="${LOGS:-$B}"; mkdir -p "$L"; cp "$raw/log.txt" "$L/log_board27_$name.txt"      # (LOGS: elsewhere than the board)
docker run --rm --memory 3g --memory-swap 3g -u "$U" -e PYTHONDONTWRITEBYTECODE=1 -v "$ROOT":/w:ro -v "$B":/b -w /w ajar-pil \
  python3 "${PAGE:-tools/board27_page.py}" "${SHOTS:-shots}" "/b/raw_$name" "/b/$name"
rm -rf "$raw"
echo "board $name: $(ls "$B/$name"/view_*.jpg | wc -l) views"
