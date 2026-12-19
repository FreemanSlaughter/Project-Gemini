#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${WIDE:-./wide}
if [[ -z ${WIDE:-} ]]; then
 g++ -O3 -std=c++17 -march=native ../highengine/search.cpp -lgmpxx -lgmp -o "$bin"
fi
cuts=(0 295 294 294 295 295 294 295 295 294 295 294 294)
pids=()
for i in "$@"; do
 "$bin" 5900 "$i" 15000000 42500 "${cuts[i]}" >logs/w$i.txt 2>logs/w$i.log &
 pids+=($!)
done
for p in "${pids[@]}"; do wait "$p"; done
