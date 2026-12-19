#!/usr/bin/env bash
set -euo pipefail
mkdir -p generated/recheck/cover
for name in optimize align evaluate; do
    g++ -std=c++17 -O3 -march=native "$name.cpp" -o "generated/recheck/$name"
done
cp excluded.txt generated/recheck/
(
    cd generated/recheck
    ./optimize
    ./align
    python3 ../../selectrows.py > rows.txt
    cmp cover/custom.13900.331 ../../cover/custom.13900.331
    python3 ../../cutoffs.py > cutoffs.txt
    cmp cutoffs.txt ../../cutoffs.txt
    python3 ../../audit.py
    ./evaluate > merit42.txt
    ./evaluate 30 > merit30.txt
)
