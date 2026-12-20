#!/bin/bash
# Reuse an executable passed as the sole argument from a directory containing the cover.
set -euo pipefail
here=$(dirname "$(realpath "$0")")
exe=$(realpath "$1")
mkdir -p build
for i in {1..8}; do
    "$exe" 15000 "$i" 24117249 12 625 56 dump 0 0 0 >build/train.$i 2>build/train.$i.log
done
python3 -B "$here/tune.py"
