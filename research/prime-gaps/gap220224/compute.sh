#!/usr/bin/env bash
# From the prime-gaps root. Set BIN for a different location of the compiled audit tools.
set -euo pipefail
out="$(dirname "$0")"
bin=${BIN:-audit}
"$bin/decimal" 13878 22767 197457 2100000000 > "$out/sieve" 2>"$out/sieve.log"
pids=()
for i in 0 1 2 3; do
  awk -v i="$i" '$2==0 && count++%4==i {print 10,13878,$1,3}' "$out/sieve" > "$out/jobs$i"
  "$bin/sprp" <"$out/jobs$i" >"$out/lane$i.log" 2>"$out/err$i" &
  pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
wc -l "$out"/lane?.log
