#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${WIDE:-./wide}
if [[ -z ${WIDE:-} ]]; then
 g++ -O3 -std=c++17 -march=native ../highengine/search.cpp -lgmpxx -lgmp -o "$bin"
fi
cuts=(0 210 213 212 209)
pids=()
for i in "$@"; do
 "$bin" 4450 "$i" 15000000 42500 "${cuts[i]}" >logs/s$i.txt 2>logs/s$i.log &
 pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
