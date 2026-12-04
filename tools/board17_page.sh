#!/bin/bash
# MAP17's and MAP18's look board page (design/map17-board.html): puts the page into the board folder that
# tools/board17_shots.sh filled (<board>/17/<n>/ and <board>/18/<n>/ view_NN.jpg, sheets/), as index.html.
# Prints which looks are shot: 0 (as it was) and 4 (its own things); looks 1 to 3 were refused and are off the page.
#   tools/board17_page.sh "$S/board17"
set -e -o pipefail
cd "$(dirname "$0")/.."
B="${1:?usage: tools/board17_page.sh <abs board folder>}"
mkdir -p "$B"
cp design/map17-board.html "$B/index.html"
for map in 17 18; do
  for n in 0 4; do
    if [ -d "$B/$map/$n" ]; then echo "MAP$map look $n: $(ls "$B/$map/$n" | wc -l) views"; else echo "MAP$map look $n: not shot yet"; fi
  done
done
echo "$B: $(find "$B" -type f | wc -l) files"
