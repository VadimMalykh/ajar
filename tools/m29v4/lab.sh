#!/bin/bash
# The joints' lab (tools/m29v4/lab_joints.py): builds map LAB29 and its pk3 into $S/lab, then plays it on the
# package $PK3 (default $S/main.pk3, main's package) with ajar_autotest $MODE and tools/m29v4/lab_$MODE.cfg; the log
# and screenshots into $S/lab/$MODE$TAG. S: the task's scratch folder.
#   S=/tmp/doomer-scratch/ajar/map29-v4 MODE=1 tools/m29v4/lab.sh
set -e
cd "$(dirname "$0")/../.."
: "${S:?S: the scratch folder of the task}"
MODE="${MODE:-1}"
PK3="${PK3:-$S/main.pk3}"
CLASSIC="${CLASSIC:-$S/main-classic.pk3}"
OUT="$S/lab/$MODE${TAG:-}"
mkdir -p "$S/lab/pk" "$OUT"
docker run --rm -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -e LAB_PINK_OLD="${LAB_PINK_OLD:-10}" --memory 3g --memory-swap 3g -v "$PWD":/work:ro \
  -v "$S":/s ajar-build:2 pypy3 /work/tools/m29v4/lab_joints.py /s/lab/pk/LAB29.wad
python3 - "$S/lab/lab29.pk3" "$S/lab/pk/LAB29.wad" tools/m29v4/lab_mapinfo.txt tools/m29v4/lab_joints.zs <<'PY'
import sys, zipfile
z = zipfile.ZipFile(sys.argv[1], "w", zipfile.ZIP_DEFLATED)
z.write(sys.argv[2], "maps/LAB29.wad")
z.write(sys.argv[3], "mapinfo.txt")
z.write(sys.argv[4], "zscript.zs")
z.close()
PY
IWAD="${IWAD:-$HOME/.config/gzdoom/doom2.wad}"
docker run --rm --memory 3g --memory-swap 3g -v "$PWD":/work:ro -v "$S":/s -v /opt/gzdoom:/opt/gzdoom:ro \
  -v "$IWAD":/iwad/doom2.wad:ro -v "$OUT":/out -v "$PK3":/pk/a.pk3:ro -v "$CLASSIC":/pk/c.pk3:ro \
  -e HOME=/tmp/home -e LD_LIBRARY_PATH=/opt/gzdoom -e LIBGL_ALWAYS_SOFTWARE=1 -e MODE="$MODE" -e EXTRA="${EXTRA:-}" \
  -e TIMEOUT="${TIMEOUT:-170}" -e MAP="${MAP:-LAB29}" ajar-tools \
  bash -c 'mkdir -p $HOME; cd /out; timeout ${TIMEOUT:-170} xvfb-run -a -s "-screen 0 1024x640x24" \
    /opt/gzdoom/gzdoom -iwad /iwad/doom2.wad -file /pk/a.pk3 /pk/c.pk3 /s/lab/lab29.pk3 -nosound -shotdir /out \
    +vid_preferbackend 1 +vid_fullscreen 0 +set ajar_autotest $((60 + MODE)) $EXTRA +map ${MAP:-LAB29} +exec /work/tools/m29v4/lab_$MODE.cfg \
    > /out/log.txt 2>&1; echo "exit=$?"; chmod -R a+rw /out'
grep -E "AJARTEST [a-zA-Z0-9_ ]+|rror|arning|Unknown|nvalid" "$OUT/log.txt" || true
