#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${FAST:-./fast}
if [[ -z ${FAST:-} ]]; then
  g++ -std=c++17 -O3 -march=native ../fast205/search205.cpp -lgmpxx -lgmp -o "$bin"
fi
pids=()
for i in 1 2 3 4; do
  starts=(0 457368000 457368000 15000000 15000000)
  cuts=(0 181 182 184 184)
  "$bin" "$i" "${starts[i]}" 15500 "${cuts[i]}" >logs/x$i.txt 2>logs/x$i.log &
  pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
tail -n1 logs/x*.log
