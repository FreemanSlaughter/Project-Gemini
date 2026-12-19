#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -march=native -std=c++17 search205.cpp -lgmpxx -lgmp -o s137
pids=()
for i in 5 6 7 8; do
  cut=181
  if ((i>=7)); then cut=182; fi
  ./s137 "$i" 976000 11000 "$cut" > "logs/r$i.txt" 2>"logs/r$i.log" &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
tail -n1 logs/r?.log
