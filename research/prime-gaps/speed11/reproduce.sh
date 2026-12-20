#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build
g++ -O3 -march=native -std=c++17 sparse.cpp -o build/sparse
g++ -O3 -march=native -std=c++17 validate.cpp -lgmpxx -lgmp -o build/validate
g++ -O3 -std=c++17 native.cpp -lgmpxx -lgmp -lcrypto -o build/native
build/validate | cmp - validation.txt
python3 -B integration.py build/sparse build/native | cmp - integration.tsv
python3 -B bench.py build/sparse build/native >build/bench.tsv
cut -f1-11 bench.tsv >build/reference.tsv
cut -f1-11 build/bench.tsv | cmp - build/reference.tsv
echo "Reproduced the sparse scanner controls, chain checks and benchmark counts."
