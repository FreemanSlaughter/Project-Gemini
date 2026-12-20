#!/usr/bin/env bash
# Validate the combined build, including the repair path for a false preliminary hit.
set -euo pipefail
here=$(cd "$(dirname "$0")" && pwd)
root=${GAP_ROOT:-$(realpath "$here"/..)}
build=$(realpath -m "${1:-$here/build}")
mkdir -p "$build"
flags=(-O3 -std=c++17 -march=native)
python3 -B "$here/hybrid.py" vec-dual-strong-lazy >"$build/sparse.cpp"
cp "$build/sparse.cpp" "$build/pair.cpp"
g++ "${flags[@]}" "$build/sparse.cpp" -o "$build/fast"
g++ "${flags[@]}" "$root/speed11/sparse.cpp" -o "$build/base"
g++ -O3 -std=c++17 "$root/speed11/native.cpp" -o "$build/native" -lgmpxx -lgmp -lcrypto
python3 -B "$root/presieve12/build.py" --root "$root" -o "$build/filter.cpp" --validation "$build/validate.cpp"
g++ "${flags[@]}" "$build/validate.cpp" -o "$build/validate" -lgmpxx -lgmp
"$build/validate" | cmp - "$root/speed11/validation.txt"
g++ "${flags[@]}" -I"$build" "$root/presieve12/check.cpp" -o "$build/sieve"
"$build/sieve" | cmp - "$root/presieve12/check.txt"
g++ "${flags[@]}" -I"$build" "$root/batch12/check.cpp" -o "$build/check" -lgmpxx -lgmp
"$build/check" > "$build/paired.txt"
python3 -B "$root/speed11/integration.py" "$build/fast" "$build/native" |cmp - "$root/speed11/integration.tsv"
python3 -B "$root/batch12/retry.py" "$build/base" "$build/fast" "$root" > "$build/retry.tsv"
echo 'Matched GMP arithmetic, sieve, full chains and known-gap controls'
cmp "$build/paired.txt" "$here/paired.txt"
cmp "$build/retry.tsv" "$here/retry.tsv"
python3 -B "$here/recovery.py" "$build" |cmp - "$here/recovery.tsv"
echo 'Forced recovery controls passed'
