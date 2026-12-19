#!/usr/bin/env bash
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
mkdir -p build cover
python3 -B "$here/prepare.py" "$1"
g++ -std=c++17 -O3 -march=native build/optimize.cpp -o build/optimize
build/optimize > build/raw.txt
cut -d' ' -f5- build/raw.txt > build/all.txt
g++ -std=c++17 -O3 -march=native -Ibuild build/evaluate.cpp -o build/eval
for width in 13600 14000 14400 14800 15200
do
    build/eval "$width" 14400 56 42.540185 build/all.txt > "build/scores.$width"
done
