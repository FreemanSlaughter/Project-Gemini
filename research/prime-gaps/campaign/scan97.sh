#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
bin=${SEARCH:-./test97}
if [[ -z ${SEARCH:-} ]]; then
    g++ -O3 -std=c++17 -march=native ../fast154/search154.cpp -lgmpxx -lgmp -o "$bin"
fi
cuts=(0 134 135 134 135 134 135 134 135 136 135 0 135 137 137 135 135)
for i in "$@"; do
    ((cuts[i]>0)) || exit 1
    "$bin" "$i" 154761000 28336 "${cuts[i]}" > "logs/m$i.txt" 2> "logs/m$i.log"
done
