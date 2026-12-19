#!/usr/bin/env bash
# Generate the positive-side witness list above 2709!.
set -euo pipefail
pids=()
for i in 0 1 2 3; do
    awk -v lane="$i" '$1>0 && $2==0 && idx++%4==lane {print 0,2709,$1,3}' audit/sieve2709 >"audit/upjobs$i"
    audit/sprp <"audit/upjobs$i" >"audit/up$i" 2>"audit/uperr$i" &
    pids+=($!)
done
for pid in "${pids[@]}"; do wait "$pid"; done
wc -l audit/up?
