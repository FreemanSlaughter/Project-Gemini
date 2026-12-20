#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
# From a clone, rerun on the command line. Generated data stay under build.
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
mkdir -p build
export OMP_NUM_THREADS=${OMP_NUM_THREADS:-4}
flags=(-O3 -std=c++17 -march=native)
g++ "${flags[@]}" -fopenmp base.cpp -o build/base
g++ "${flags[@]}" -fopenmp sieve.cpp -o build/sieve
g++ "${flags[@]}" ../speed11/sparse.cpp -o build/chain
g++ -O3 -std=c++17 ../speed11/native.cpp -o build/native -lgmpxx -lgmp -lcrypto
build/base build/primes.dat
echo 'faf729fda3e1843c395a31726ab7c5020ed2a15c56d26029e57bcc32720382bc  build/primes.dat' |sha256sum -c -
build/sieve build/primes.dat 147000000000000000000 134217728 4 >build/full.txt
build/sieve build/primes.dat 147000000016106127360 699115608 4 >>build/full.txt
cmp build/full.txt full.txt
python3 overlap.py build/chain >build/overlap.txt
cmp build/overlap.txt overlap.txt
python3 search.py build/chain build/work --threads "$OMP_NUM_THREADS" >build/scans.tsv
cmp build/scans.tsv scans.tsv
python3 chains.py build/native build/work --stride 512 >build/replay.tsv
cmp build/replay.tsv replay.tsv
python3 excerpts.py --generate build/work build/chain |cmp - excerpts.tsv
python3 excerpts.py |cmp - excerpts.txt
python3 joins.py |cmp - joins.tsv
python3 verify.py |cmp - summary.txt
echo 'Full scan, chain hashes, sampled GMP checks and gap proofs match.'
