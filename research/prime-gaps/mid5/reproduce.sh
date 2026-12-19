#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p generated/recheck/cover
for name in optimize align evaluate; do
    g++ -std=c++17 -O3 -march=native "$name.cpp" -o "generated/recheck/$name"
done
cp prior.txt generated/recheck/
(
    cd generated/recheck
    ./optimize
    ./align
    python3 -B ../../choose.py > ranking.txt
    head -n 8 ranking.txt | cmp - ../../ranking.txt
    cmp cover/custom.4400.137 ../../cover/custom.4400.137
    for width in 4400 4600 4800 5000 5200 5400 5600 5800 6000; do
        ./evaluate 42.540185 "$width" "cover/custom.$width.137" > "s$width"
        ./evaluate 30.18804 "$width" "cover/custom.$width.137" > "t$width"
    done
    cmp s4400 ../../merit42.txt
    cmp t4400 ../../merit30.txt
    python3 -B ../../compare.py | cmp - ../../widths.tsv
    python3 -B ../../audit.py
)
