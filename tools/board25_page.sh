#!/bin/bash
# MAP25's look board page (design/map25-board.html): assembles the folder to publish.
#   tools/board25_page.sh <outdir>
# copies the page, and from build/board25/look<n>/ (tools/board25_shots.sh; build/board25 may be a link off the
# /data disk): 0/ every view of the level as it is today; i/ the views THEN and NOW not taken of look 1 (the
# Institute's dressing: the same in every look); 1/ 2/ 3/ each Doom look's taken views (TAKEN below: the views
# the tour shoots with the place's region taken). A look not shot yet is skipped. Prints how many files.
set -e -o pipefail
cd "$(dirname "$0")/.."
out="${1:?usage: tools/board25_page.sh <outdir>}"
B="$(readlink -f build/board25)"
TAKEN=" 2 5 8 11 14 16 19 22 24 26 28 31 34 37 42 44 47 52 57 59 62 65 70 76 78 84 "
mkdir -p "$out"
cp design/map25-board.html "$out/"
for n in 0 i 1 2 3; do
  src="$B/look$n"; [ $n = i ] && src="$B/look1"
  if [ ! -d "$src" ]; then echo "look $n: not shot yet, skipped"; continue; fi
  rm -rf "$out/$n"; mkdir -p "$out/$n"
  for v in $(seq 0 84); do
    case "$TAKEN" in *" $v "*) t=1 ;; *) t=0 ;; esac
    [ $n = i ] && [ $t = 1 ] && continue
    [ $n != i ] && [ $n != 0 ] && [ $t = 0 ] && continue
    cp "$src/$(printf 'view_%02d.jpg' "$v")" "$out/$n/"
  done
  echo "look $n: $(ls "$out/$n" | wc -l) views"
done
echo "$out: $(find "$out" -type f | wc -l) files"
