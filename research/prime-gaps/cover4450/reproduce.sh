#!/usr/bin/env bash
set -euo pipefail
mkdir -p generated/recheck/cover
for name in optimize align evaluate; do
    g++ -std=c++17 -O3 -march=native "$name.cpp" -o "generated/recheck/$name"
done
cp prior.txt generated/recheck/
(
    cd generated/recheck
    ./optimize
    ./align
    python3 ../../selectrows.py > preliminary.txt
    cmp cover/custom.4450.137 ../../cover/custom.4450.137
    ./evaluate 42.541 > merit42.txt
    ./evaluate 31.5 > merit31.txt
    cmp merit42.txt ../../merit42.txt
    cmp merit31.txt ../../merit31.txt
    python3 ../../audit.py
)
