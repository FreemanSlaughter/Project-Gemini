#!/usr/bin/env bash
set -euo pipefail
root=$(realpath "${1:-..}")
mkdir -p build cover
python3 -B "$root/larger7/prepare.py" "$root"
g++ -std=c++17 -march=native -O3 -Ibuild divisors.cpp -o build/divisors
build/divisors >build/raw.txt 2>build/all.txt
cut -d' ' -f7- build/raw.txt >build/candidates.txt
g++ -std=c++17 -march=native -O3 -Ibuild build/evaluate.cpp -o build/eval
build/eval 13800 13800 56 42.540185 build/candidates.txt >build/scores.txt
build/eval 14000 13800 56 42.540185 build/candidates.txt >build/long.txt
python3 -B select_rows.py "$root"
