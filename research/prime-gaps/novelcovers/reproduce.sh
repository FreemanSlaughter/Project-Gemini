#!/usr/bin/env bash
# Run from this directory. All regenerated files stay in a separate staging directory.
set -euo pipefail
here="$(pwd)"
work=generated/recheck
mkdir -p "$work"
g++ -std=c++17 -O3 -march=native score.cpp -o "$work"/score
g++ -std=c++17 -O3 -march=native refine.cpp -o "$work"/refine
cp prior.txt "$work"
(
  cd "$work"
  ./score "$here"/../records/merits.txt
  ./refine "$here"/../records/merits.txt
  python3 "$here"/choose.py > candidates.txt
  for f in candidates.txt *.3950.137; do
    cmp "$f" "$here"/"$f"
  done
)
python3 validate.py
