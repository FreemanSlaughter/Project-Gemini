#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -march=native -std=c++17 search205.cpp -lgmpxx -lgmp -o s137
pids=()
for i in 5 6 7 8; do
  cut=179
  if ((i>=7)); then cut=180; fi
  ./s137 "$i" 181200000 30000 "$cut" > "logs/q$i.txt" 2>"logs/q$i.log" &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
tail -n1 logs/q?.log
