#!/usr/bin/env bash
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset GAP_ROOT
threads=${THREADS:-4}
bash ../fast12/controls.sh "$PWD/build"
g++ -O3 -std=c++17 -I../speed11 shortfall.cpp -o build/shortfall -lgmpxx -lgmp -lcrypto
python3 controls.py build |cmp - controls.txt
python3 search.py build/base build/native build/work 0 19 --threads "$threads" >build/start.tsv
python3 search.py build/fast build/native build/work 20 199 --threads "$threads" >build/end.tsv
{ cat build/start.tsv; tail -n +2 build/end.tsv; } >build/scans.tsv
cmp build/scans.tsv scans.tsv
python3 search.py build/base build/native build/holdout 100 100 --threads 1 >build/holdout.tsv
cmp build/holdout.tsv holdout.tsv
cmp build/holdout/0100.bin build/work/0100.bin
python3 recover.py build/shortfall build/work build
cmp build/shortfalls.tsv shortfalls.tsv
cmp build/gaps.tsv gaps.tsv
python3 samples.py --generate build/work |cmp - samples.tsv
python3 samples.py |cmp - samples.txt
python3 joins.py |cmp - joins.tsv
python3 verify.py |cmp - summary.txt
python3 -IBSO ../check11/gap.py verify proofs/*.json |cmp - verified.txt
echo "Matched all chains, sampled GMP checks, recovered gaps, joins and certificates."
