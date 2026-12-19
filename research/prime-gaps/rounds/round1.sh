#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -march=native -std=c++17 ../search.cpp -lgmpxx -lgmp -o s97
pids=()
cuts=(0 136 135 136 137)
for i in 1 2 3 4; do
  ./s97 "$i" 2953820000 22500 "${cuts[i]}" > "logs/p$i.txt" 2>"logs/p$i.log" &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
tail -n1 logs/p?.log
