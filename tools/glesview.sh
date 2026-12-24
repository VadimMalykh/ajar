#!/bin/bash
# Pictures through the doors tools/portalcheck.py names, under both backends, and what differs in them (PLAN.md, "The GLES
# doors viewed"; the views: src/zscript/glesview.zs; the compare: tools/glesview.py).
#   PK=<folder with ajar.pk3 and ajar-classic.pk3> OUT=<scratch folder> tools/glesview.sh [MAP ...]
#   ENTRIES="203@102*" OUT=... tools/glesview.sh MAP26      these entries (glesview.zs), not portalcheck's
#   NATURAL=1 ...           in the level's own light (else at full light, green: the two backends light a room differently,
#                           and only at full light is a difference a thing drawn)
# With no map named: every map with a portal in the list ($OUT/list.txt, made when it is not there). A map in both
# packages is viewed as the classic package has it. Output: $OUT/keep/*.jpg, a line per stand in $OUT/found.txt (the
# candidates: `awk '$5>0'`), $OUT/said.txt (stands with no opening to take them at). About a second a stand and backend.
set -e
cd "$(dirname "$0")/.."
PK="${PK:-$PWD/build}"
: "${OUT:?a scratch folder}"
mkdir -p "$OUT/keep"
LIT=lit/; [ -n "$NATURAL" ] && LIT=
LIMIT="--memory 3g --memory-swap 3g --user $(id -u):$(id -g) -e PYTHONDONTWRITEBYTECODE=1"
if [ ! -s "$OUT/list.txt" ]; then
  # (a map of the classic package stands for the other's)
  docker run --rm $LIMIT -v "$PWD":/work:ro -v "$PK":/pk:ro -w /work/tools ajar-tools bash -c \
    'python3 portalcheck.py /pk/ajar-classic.pk3 all --shown > /tmp/c; python3 portalcheck.py /pk/ajar.pk3 all --shown > /tmp/a; cat /tmp/c; grep -vwFf <(cut -d" " -f1 /tmp/c | sort -u) /tmp/a' > "$OUT/list.txt"
fi
MAPS="${*:-$(cut -d' ' -f1 "$OUT/list.txt" | sort -u)}"
for m in $MAPS; do
  runs="${ENTRIES:-$(python3 -B tools/glesview.py entries "$OUT/list.txt" $m)}"
  for e in $runs; do
    for b in 0 2; do
      rm -rf "$OUT/raw$b"
      DOCKER_ARGS="-v $PK:/pk:ro $LIMIT" PK3=../pk/ajar.pk3 CLASSIC=../pk/ajar-classic.pk3 CFG=glesview.cfg MAP=$m MODE=0 TIMEOUT="${TIMEOUT:-900}" \
        EXTRA="+vid_preferbackend $b +set r_drawplayersprites 0 +set screenblocks 12 +set crosshair 0 +set screenshot_quiet 1 +set con_notifylines 0 +set enablescriptscreenshot 1 +set ajar_glesview $LIT$e" \
        tools/smoke.sh "$OUT/raw$b" > "$OUT/smoke.txt" 2>&1
      # (1 is Vulkan: the container has none, and GZDoom falls back to GLES by itself and says nothing: so 0, desktop OpenGL)
      [ "$(grep -c "GLES choosing" "$OUT/raw$b/log.txt")" = $((b / 2)) ] || { echo "$m $e: asked for backend $b, got another"; exit 1; }
      grep -q glesviewDone "$OUT/raw$b/log.txt" || { echo "$m $e backend $b: not run to its end"; tail -n 5 "$OUT/raw$b/log.txt"; continue 2; }
    done
    grep "info glesview" "$OUT/raw2/log.txt" >> "$OUT/said.txt" || true
    docker run --rm $LIMIT -v "$PWD":/work:ro -v "$OUT":/o ajar-pil python3 /work/tools/glesview.py keep /o/raw0 /o/raw2 /o/keep >> "$OUT/found.txt"
    echo "$m $e: $(grep -c "" "$OUT/found.txt") stands so far"
  done
done
rm -rf "$OUT"/raw[02]
echo "glesview: done"
