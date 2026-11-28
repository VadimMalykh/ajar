#!/bin/bash
# MAP24's look board page (design/map24-board.html): assembles the folder to publish.
#   tools/board24_page.sh <outdir>
# copies the page under its own name, the views it shows (the list VIEWS at the top of its script) from
# build/board24/look<n>/ into <outdir>/<n>/ (0 the level before the choice, 1..3 the looks, 4 the level as chosen:
# the mix, BEFORE look 2, THEN and NOW look 4; a look not shot yet is skipped and the page shows an empty tile), the
# swatches (SW for looks 1..3, SW4 for look 4) from build/board24/tex_<n>/ into <outdir>/tex/, and prints how
# many files the folder holds. build/board24 may be a link off the /data disk (tools/board24_shots.sh): it is read
# by its real path.
set -e -o pipefail
cd "$(dirname "$0")/.."
out="${1:?usage: tools/board24_page.sh <outdir>}"
page=design/map24-board.html
B="$(readlink -f build/board24)"
views=$(awk '/^const VIEWS = \[/{f=1} f{print} f&&/\];/{exit}' "$page" | sed 's/.*\[//; s/\].*//' | tr -d ' \n' | tr ',' ' ')
sws=$(sed -n 's/^const SW = \[\(.*\)\];.*/\1/p' "$page" | tr -d '" ' | tr ',' ' ')
sws4=$(sed -n 's/^const SW4 = \[\(.*\)\];.*/\1/p' "$page" | tr -d '" ' | tr ',' ' ')
[ -n "$views" ] && [ -n "$sws" ] && [ -n "$sws4" ] || { echo "no VIEWS or SW in $page"; exit 1; }
mkdir -p "$out"
cp "$page" "$out/"
for n in 0 1 2 3 4; do
  if [ ! -d "$B/look$n" ]; then echo "look $n: not shot yet, skipped"; continue; fi
  rm -rf "$out/$n"; mkdir -p "$out/$n"
  miss=0
  for v in $views; do
    f="$B/look$n/$(printf 'view_%02d.jpg' "$v")"
    if [ -f "$f" ]; then cp "$f" "$out/$n/"; else miss=$((miss + 1)); fi
  done
  echo "look $n: $(ls "$out/$n" | wc -l) views$([ $miss = 0 ] || echo ", $miss MISSING")"
done
mkdir -p "$out/tex"
for n in 1 2 3 4; do
  [ -d "$B/tex_$n" ] || continue
  list=$sws; [ $n = 4 ] && list=$sws4
  for t in $list; do
    f="$B/tex_$n/AJ4$n$t.png"
    if [ -f "$f" ]; then cp "$f" "$out/tex/"; else echo "swatch AJ4$n$t.png MISSING"; fi
  done
done
echo "$out: $(find "$out" -type f | wc -l) files"
