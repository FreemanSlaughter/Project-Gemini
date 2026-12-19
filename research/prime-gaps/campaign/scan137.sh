#!/usr/bin/env bash
# From a working copy. The binaries and search outputs will be replaced.
set -euo pipefail
cd "$(dirname "$0")"
g++ -O3 -std=c++17 -march=native ../rounds/search205.cpp -lgmpxx -lgmp -o reference
g++ -O3 -std=c++17 -march=native ../fast205/search205.cpp -lgmpxx -lgmp -o fast
cuts=(0 182 181 182 182 183 183 181 182)
for i in "$@"; do
    bin=./fast
    if ((i<=2)); then bin=./reference; fi
    group=d
    blocks=42500
    if ((i>=7)); then group=t; blocks=27000; fi
    "$bin" "$i" 15000000 "$blocks" "${cuts[i]}" > "logs/$group$i.txt" 2> "logs/$group$i.log"
done
