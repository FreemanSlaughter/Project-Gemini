#!/bin/bash
set -eu
cd "$(dirname "$0")"
python3 make_model.py
g++ -std=c++17 -march=native -O3 model.cpp -lgmpxx -lgmp -o model
for Q in 6997 65521; do
    for K in 11 64 256; do
        ./model "$Q" 4674217008 "$K" 5 36
    done
done
