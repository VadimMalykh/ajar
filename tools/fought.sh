#!/bin/bash
# The fought walk (src/zscript/foughtwalk.zs): a map's scripted walk on skill 3 with its monsters in, fought by a simple
# hand, RUNS times (3), and its tables.
#   tools/fought.sh MAP30 47 <out>     (MAP17 20 <out>, MAP21 50 <out>, MAP29 52 <out>, MAP27 56 <out>; RUNS=1, TIMEOUT=2400 seconds a run, SKILL=3, PK3 and EXTRA as smoke.sh's)
#   and MAP22 58 <out>, MAP23 60 <out>
# <out>/run1 .. runN: each run's log.txt, its pictures (one at each death and when health first falls under 25 in a fight;
# the log's FOUGHTNOTE says where) and its table, fights.txt; <out>/fights.txt: all runs, and place by place how they differ.
# (MAP19 66 <out>: the whole level, from the pass hall to the way out; TIMEOUT=7200 on a busy machine)
# (MAP20 64 <out>: the whole level, from the changing room to the way out; TIMEOUT=3600 on a busy machine)
# (MAP24 62 <out>: from the lobby to the way out)
# (MAP25 68 <out>: the whole level, from the hall to the way out, NOW, THEN and AFTER; TIMEOUT=7200 on a busy machine)
# (MAP28 54 <out>: the whole level, from AFTER to the brass frame)
set -e
cd "$(dirname "$0")/.."
MAP="$1"; MODE="$2"; OUT="$3"
[ -n "$OUT" ] || { echo "usage: tools/fought.sh MAP30 47 <out>"; exit 2; }
mkdir -p "$OUT"; OUT="$(cd "$OUT" && pwd)"
for ((r = 1; r <= ${RUNS:-3}; r++)); do
  rm -rf "$OUT/run$r"
  MAP="$MAP" MODE="$MODE" TIMEOUT="${TIMEOUT:-2400}" EXTRA="+skill $((${SKILL:-3} - 1)) $EXTRA" tools/smoke.sh "$OUT/run$r" > "$OUT/run$r.smoke.txt" 2>&1 || true
  echo "run $r: $(grep -m1 '^FOUGHTEND' "$OUT/run$r/log.txt" || echo 'no end: see its log'); walk's checks failed: $(grep -E '^AJARTEST [A-Za-z0-9_]+=0( |$)' "$OUT/run$r/log.txt" | grep -vc "^AJARTEST t=" || true)"
done
docker run --rm --network none -u "$(id -u):$(id -g)" -e PYTHONDONTWRITEBYTECODE=1 -v "$PWD/tools":/tools:ro -v "$OUT":/out ajar-tools python3 /tools/foughttable.py /out
