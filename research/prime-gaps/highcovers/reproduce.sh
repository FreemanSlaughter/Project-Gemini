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
    cmp cover/custom.5900.137 ../../cover/custom.5900.137
    ./evaluate > model.txt
    python3 ../../audit.py
)
