#!/usr/bin/env bash
# Run from the directory containing this script. Keep the original covers.
set -euo pipefail
g++ -O3 -std=c++17 -march=native pool.cpp -o pool
for divisor in 30 6 210 570 330 42 2310; do
  ./pool 2850 97 1400 "345$divisor" "$divisor"
done >pool.txt
python3 select_covers.py 2850 97 >check.2850.97
cmp check.2850.97 custom.2850.97
