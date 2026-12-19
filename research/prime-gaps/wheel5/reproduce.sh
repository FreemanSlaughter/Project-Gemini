#!/usr/bin/env bash
set -euo pipefail
mkdir -p generated/recheck/cover
g++ -O3 -std=c++17 -march=native optimize.cpp -o generated/recheck/optimize
g++ -O3 -std=c++17 -march=native eval.cpp -o generated/recheck/evaluate
cp previous.txt excluded.txt generated/recheck/
(
    cd generated/recheck
    ./optimize > candidates.txt
    cut -d' ' -f5- candidates.txt > covers.txt
    ./evaluate 42.541 covers.txt > estimates.txt
    python3 -B ../../selectrows.py > rows.txt
    cmp cover/custom.12000.331 ../../cover/custom.12000.331
    cmp rows.txt ../../rows.txt
    ./evaluate 42.541 > merit42.txt
    cmp merit42.txt ../../merit42.txt
    python3 -B ../../sweep.py > widths.txt
    cmp widths.txt ../../widths.txt
    python3 -B ../../audit.py
)
