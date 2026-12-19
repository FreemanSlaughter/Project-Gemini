#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${WIDE:-./wide}
if [[ -z ${WIDE:-} ]]; then
    g++ -O3 -std=c++17 -march=native ../highengine/search.cpp -lgmpxx -lgmp -o "$bin"
fi
pids=()
for i in 3 4; do
    "$bin" 3950 "$i" 268952000 27000 184 >logs/y$i.txt 2>logs/y$i.log &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
