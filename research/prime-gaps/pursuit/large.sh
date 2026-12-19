#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${LARGE:-./large}
if [[ -z ${LARGE:-} ]]; then
    g++ -O3 -march=native -std=c++17 -DPROFILE331 ../highengine/search.cpp -lgmpxx -lgmp -o "$bin"
fi
cuts=(0 578 579 580 579 580 580 586 580)
pids=()
for i in "$@";do
    "$bin" 13900 "$i" 2500000000 12000 "${cuts[i]}" >logs/b$i.txt 2>logs/b$i.log &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
